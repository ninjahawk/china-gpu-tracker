"""Extract every GPU observation from the KernelSchema evidence bundle.

Input : data/raw/evidence/kernelschema_gpu_records.tar.gz (made by fetch.py)
Output: data/derived/observations.csv  one row per (file, record) that names a GPU
        data/derived/gpus.csv          one row per distinct GPU UUID
        data/derived/hosts.csv         one row per distinct host (pod) name

A GPU UUID is NVIDIA's per-board identifier (nvidia-smi -L, cudaDeviceProp.uuid);
it is burned into the board, so two records with the same UUID are the same
physical GPU and two different UUIDs are two different GPUs.
"""
import csv
import io
import json
import os
import re
import tarfile
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAR = os.path.join(ROOT, "data", "raw", "evidence", "kernelschema_gpu_records.tar.gz")
OUT = os.path.join(ROOT, "data", "derived")

UUID_RE = re.compile(r"(?:GPU-)?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})")
GPU_UUID_TEXT_RE = re.compile(r"GPU-([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})")
# nvidia-smi --query-gpu=name,uuid,... rows
SMI_ROW_RE = re.compile(r"(NVIDIA [A-Za-z0-9 ]+?)\s*,\s*GPU-([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})")
BUS_RE = re.compile(r"GPU ([0-9A-Fa-f]{8}):([0-9A-Fa-f]{2}):([0-9A-Fa-f]{2})\.(\d)")
HOST_RE = re.compile(r"agate-[a-z0-9]+-asi-[a-z0-9-]+-worker-[a-z0-9]{5}")


def norm_uuid(u):
    m = UUID_RE.search(u.lower()) if u else None
    return m.group(1) if m else ""


def snapshot_of(path):
    m = re.search(r"(aka-[a-z0-9-]+-\d{8})", path)
    return m.group(1) if m else "other"


def parse_host(h):
    """agate-l20d-asi-wlcb-ai-infra-lj-01-1-0-v1-kt9c7-wo-worker-w7kn5
       -> gpu_label=l20d, site=wlcb, cluster=asi-wlcb-ai-infra-lj-01, pool=<everything before -worker-xxxxx>"""
    m = re.match(r"agate-([a-z0-9]+)-(asi-([a-z0-9]+)-(?:[a-z-]+-)?lj-\d+)-(.*)-worker-([a-z0-9]{5})$", h)
    if not m:
        return {}
    return {"gpu_label": m.group(1), "cluster": m.group(2), "site": m.group(3),
            "pool": h[: -len("-worker-" + m.group(5))], "pod_suffix": m.group(5)}


def walk_json(o, cb, parent=None):
    if isinstance(o, dict):
        cb(o, parent)
        for v in o.values():
            walk_json(v, cb, o)
    elif isinstance(o, list):
        for v in o:
            walk_json(v, cb, parent)


def ncu_attrs(text):
    rows = list(csv.reader(io.StringIO(text)))
    for i, r in enumerate(rows):
        if r and r[0] == "ID":
            hdr = r
            for row in rows[i + 1:]:
                if len(row) == len(hdr):
                    d = dict(zip(hdr, row))
                    if d.get("device__attribute_display_name"):
                        return d
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    obs = []
    files = {}
    with tarfile.open(TAR) as t:
        for m in t.getmembers():
            if m.isfile():
                files[m.name] = t.extractfile(m).read().decode("utf-8", "replace")

    # pass 1: JSON environment records
    for path, text in files.items():
        if not path.endswith(".json"):
            continue
        try:
            doc = json.loads(text)
        except Exception:
            continue

        def cb(d, parent):
            u = norm_uuid(str(d.get("gpu_uuid", "") or d.get("uuid", "")))
            if not u or not ("gpu_uuid" in d or "name" in d or "host" in d):
                return
            if "session_id" in d:  # agent-session uuids, not GPUs
                return
            bus = ""
            mb = BUS_RE.search(str(d.get("clock_lock_output", "")))
            if mb:
                bus = mb.group(2).upper()
            fin = (parent or {}).get("finished_at", "") if isinstance(parent, dict) else ""
            sta = (parent or {}).get("started_at", "") if isinstance(parent, dict) else ""
            host = d.get("host", "")
            obs.append({
                "file": path, "snapshot": snapshot_of(path),
                "kind": "env_host" if host else ("env_device" if "name" in d else "uuid_ref"),
                "uuid": u, "name": str(d.get("name", "")).strip(), "host": host,
                "pci_bus": bus, "sm_count": d.get("sm_count", ""),
                "cpu_affinity": ";".join(map(str, d.get("cpu_affinity", []) or [])),
                "driver": d.get("driver", ""), "job_id": d.get("job_id", ""),
                "started_at": sta, "finished_at": fin, "total_memory": "", "cc": "",
                "pci_device_id": "", "pci_ext_device_id": "", "pci_subsys_id": "",
            })
        walk_json(doc, cb)

    # pass 2: ncu CSVs, linked to the UUID of the result.json in the same folder
    folder_uuid = defaultdict(set)
    for o in obs:
        if o["kind"] == "env_device":
            folder_uuid[os.path.dirname(o["file"])].add(o["uuid"])
    for path, text in files.items():
        if not path.endswith(".csv"):
            continue
        a = ncu_attrs(text)
        if not a:
            continue
        us = folder_uuid.get(os.path.dirname(path), set())
        obs.append({
            "file": path, "snapshot": snapshot_of(path), "kind": "ncu_device",
            "uuid": next(iter(us)) if len(us) == 1 else "",
            "name": a.get("device__attribute_display_name", "").strip(), "host": "",
            "pci_bus": "%02X" % int(a.get("device__attribute_pci_bus_id", "0") or 0),
            "sm_count": a.get("device__attribute_multiprocessor_count", ""),
            "cpu_affinity": "", "driver": "", "job_id": "", "started_at": "", "finished_at": "",
            "total_memory": a.get("device__attribute_total_memory", ""),
            "cc": a.get("device__attribute_compute_capability_major", "") + "." +
                  a.get("device__attribute_compute_capability_minor", ""),
            "pci_device_id": "%08X" % int(a.get("device__attribute_gpu_pci_device_id", "0") or 0),
            "pci_ext_device_id": "%04X" % int(a.get("device__attribute_gpu_pci_ext_device_id", "0") or 0),
            "pci_subsys_id": "%08X" % int(a.get("device__attribute_gpu_pci_sub_system_id", "0") or 0),
        })

    # pass 3: nvidia-smi query output embedded as text ("NVIDIA L20D, GPU-<uuid>, ..."),
    # one row per (file, uuid) so that re-sightings in other runs count as recaptures
    blank = {"host": "", "pci_bus": "", "sm_count": "", "cpu_affinity": "", "driver": "",
             "job_id": "", "started_at": "", "finished_at": "", "total_memory": "", "cc": "",
             "pci_device_id": "", "pci_ext_device_id": "", "pci_subsys_id": ""}
    for path, text in files.items():
        got = set()
        for m in SMI_ROW_RE.finditer(text):
            u = m.group(2).lower()
            if u not in got:
                got.add(u)
                obs.append({"file": path, "snapshot": snapshot_of(path), "kind": "smi_text",
                            "uuid": u, "name": m.group(1).strip(), **blank})
        # any other GPU-<uuid> string not covered by a structured record or an smi row
        seen = {o["uuid"] for o in obs}
        for m in GPU_UUID_TEXT_RE.finditer(text):
            u = m.group(1).lower()
            if u not in seen and u not in got:
                got.add(u)
                obs.append({"file": path, "snapshot": snapshot_of(path), "kind": "text_only",
                            "uuid": u, "name": "", **blank})

    # host strings that appear in text without a UUID next to them
    host_text = defaultdict(set)
    for path, text in files.items():
        for h in HOST_RE.findall(text):
            host_text[h].add(path)

    cols = ["file", "snapshot", "kind", "uuid", "name", "host", "pci_bus", "sm_count",
            "cpu_affinity", "driver", "job_id", "started_at", "finished_at", "total_memory", "cc",
            "pci_device_id", "pci_ext_device_id", "pci_subsys_id"]
    obs.sort(key=lambda o: (o["uuid"], o["file"], o["kind"]))
    with open(os.path.join(OUT, "observations.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(obs)

    # per-GPU table
    g = defaultdict(lambda: defaultdict(set))
    for o in obs:
        if not o["uuid"]:
            continue
        r = g[o["uuid"]]
        for k in ("name", "host", "pci_bus", "sm_count", "snapshot", "total_memory", "cc",
                  "pci_ext_device_id", "driver", "kind"):
            if o[k] != "":
                r[k].add(str(o[k]))
        r["file"].add(o["file"])
        if o["finished_at"] != "":
            r["finished_at"].add(float(o["finished_at"]))
    gcols = ["uuid", "names", "hosts", "clusters", "sites", "pci_buses", "sm_counts",
             "total_memory", "cc", "pci_ext_device_id", "snapshots", "kinds", "n_files",
             "first_seen_unix", "last_seen_unix"]
    with open(os.path.join(OUT, "gpus.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(gcols)
        for u in sorted(g):
            r = g[u]
            hp = [parse_host(h) for h in r["host"]]
            ts = sorted(r["finished_at"])
            w.writerow([u, "|".join(sorted(r["name"])), "|".join(sorted(r["host"])),
                        "|".join(sorted({p.get("cluster", "") for p in hp} - {""})),
                        "|".join(sorted({p.get("site", "") for p in hp} - {""})),
                        "|".join(sorted(r["pci_bus"])), "|".join(sorted(r["sm_count"])),
                        "|".join(sorted(r["total_memory"])), "|".join(sorted(r["cc"])),
                        "|".join(sorted(r["pci_ext_device_id"])),
                        "|".join(sorted(r["snapshot"])), "|".join(sorted(r["kind"])),
                        len(r["file"]), ts[0] if ts else "", ts[-1] if ts else ""])

    # per-host table
    hosts = defaultdict(set)
    for o in obs:
        if o["host"]:
            hosts[o["host"]].add(o["uuid"])
    for h in host_text:
        hosts.setdefault(h, set())
    with open(os.path.join(OUT, "hosts.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["host", "gpu_label", "site", "cluster", "pool", "n_uuids", "uuids", "n_text_files"])
        for h in sorted(hosts):
            p = parse_host(h)
            w.writerow([h, p.get("gpu_label", ""), p.get("site", ""), p.get("cluster", ""),
                        p.get("pool", ""), len(hosts[h]), "|".join(sorted(hosts[h])),
                        len(host_text.get(h, ()))])
    print(f"observations={len(obs)} gpus={len(g)} hosts={len(hosts)}")


if __name__ == "__main__":
    main()
