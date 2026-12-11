"""Audits requested by the adversarial review of the reproduction.

Writes data/derived/ledger.csv           one row per UUID with every kind of evidence
       results/inclusion_hierarchy.md    counts under increasingly strict inclusion rules
       results/audit.json / audit.md     the individual audit results

Audits
  B   independent extraction: every UUID-shaped string in every tracked file of the
      snapshot, classified by context, compared with the main extraction (pipeline A)
  MIG / vGPU / desensitization: token search over the whole snapshot
  predicate: objects rejected for session_id, objects with both gpu_uuid and uuid
  conflicts: any UUID with more than one value of name / bus / SM count / memory / host
  pci: full domain:bus:device.function tuples, invariance of domain/device/function
  csv-link: the Nsight CSV's own PCI bus vs the bus of the UUID it is linked to
  persistence: UUIDs seen by more than one tool and on more than one date
  copies: identical measurement payloads under different UUIDs (copy-and-substitute test)
"""
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import tarfile
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DER = os.path.join(ROOT, "data", "derived")
RES = os.path.join(ROOT, "results")
KS = os.path.join(ROOT, "data", "raw", "repos", "KernelSchema")
TAR = os.path.join(ROOT, "data", "raw", "evidence", "kernelschema_gpu_records.tar.gz")

UUID_ANY = re.compile(r"(?<![0-9a-fA-F])([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})(?![0-9a-fA-F])")
BUS_FULL = re.compile(r"GPU ([0-9A-Fa-f]{8}):([0-9A-Fa-f]{2}):([0-9A-Fa-f]{2})\.(\d)")


def tracked_files():
    """(path, text) for every tracked text file of the pinned snapshot; falls back to the bundle."""
    if os.path.isdir(os.path.join(KS, ".git")):
        names = subprocess.run(["git", "ls-files", "-z"], cwd=KS, capture_output=True).stdout.split(b"\0")
        for n in names:
            if not n:
                continue
            p = os.path.join(KS, n.decode())
            try:
                with open(p, "rb") as f:
                    b = f.read()
            except OSError:
                continue
            if b"\0" in b[:4096]:
                continue
            yield n.decode(), b.decode("utf-8", "replace")
    else:
        with tarfile.open(TAR) as t:
            for m in t.getmembers():
                if m.isfile():
                    yield m.name, t.extractfile(m).read().decode("utf-8", "replace")


def context_class(text, start, end):
    pre = text[max(0, start - 60):start]
    if pre.endswith("GPU-") or pre.endswith("gpu-"):
        return "GPU- prefix"
    m = re.search(r'"([A-Za-z_]+)"\s*:\s*"?$', pre)
    if m:
        return "key:" + m.group(1)
    m = re.search(r"([A-Za-z_]+)\s*[=:]\s*$", pre)
    if m:
        return "kv:" + m.group(1)
    return "bare"


def main():
    obs = list(csv.DictReader(open(os.path.join(DER, "observations.csv"))))
    gpus = list(csv.DictReader(open(os.path.join(DER, "gpus.csv"))))
    A = {g["uuid"] for g in gpus}
    out = {}

    # ---------- B: independent extraction over every tracked file ----------
    ctx = defaultdict(Counter)
    where = defaultdict(set)
    tokens = Counter()
    TOK = ["MIG-GPU-", "mig.mode", "gpu_instance_id", "compute_instance_id", "GPU Instance",
           "vGPU", "Virtualization Mode", "Host VGPU", "hypervisor", "passthrough",
           "topology.kubernetes.io", "nodeName", "desensitiz", "DESENSITIZ", "脱敏"]
    tok_files = defaultdict(list)
    n_files = 0
    gpu_line = re.compile(r"L20D|B300|nvidia|gpu|cuda_visible", re.I)
    on_gpu_line = set()
    for path, text in tracked_files():
        n_files += 1
        for line in text.splitlines():
            if gpu_line.search(line):
                on_gpu_line.update(m.group(1).lower() for m in UUID_ANY.finditer(line))
        for t in TOK:
            if t in text:
                tokens[t] += 1
                if len(tok_files[t]) < 3:
                    tok_files[t].append(path)
        for m in UUID_ANY.finditer(text):
            u = m.group(1).lower()
            c = context_class(text, m.start(), m.end())
            ctx[u][c] += 1
            where[u].add(path)
    # a UUID is a GPU candidate in pipeline B if it ever appears with a GPU- prefix or under a
    # key that names a GPU; everything else (session ids, request ids, ...) is listed by key
    gpu_keys = {"key:gpu_uuid", "GPU- prefix", "key:gpu", "kv:gpu_uuid", "kv:CUDA_VISIBLE_DEVICES",
                "kv:NVIDIA_VISIBLE_DEVICES"}
    B = {u for u, c in ctx.items() if set(c) & gpu_keys}
    # UUIDs that appear only under a generic "uuid" key: check what objects they sit in
    generic = {u for u, c in ctx.items() if set(c) == {"key:uuid"}}
    non_gpu_keys = Counter()
    for u, c in ctx.items():
        if u not in B:
            for k in c:
                non_gpu_keys[k] += 1
    out["pipeline_b"] = {
        "files_scanned": n_files, "uuid_strings": len(ctx), "gpu_candidates_B": len(B),
        "A": len(A), "A_and_B": len(A & B), "A_only": sorted(A - B), "B_only": sorted(B - A),
        "B_only_where": {u: sorted(where[u])[:3] for u in sorted(B - A)},
        "generic_uuid_key_only": len(generic), "generic_in_A": len(generic & A),
        # recall check: UUID strings on any line that mentions a GPU term but are not in A
        "on_gpu_lines_not_in_A": len(on_gpu_line - A),
        "on_gpu_lines_not_in_A_contexts": Counter(k for u in on_gpu_line - A for k in ctx[u]).most_common(8),
        "non_gpu_contexts_top": non_gpu_keys.most_common(12),
    }
    out["tokens"] = {t: {"files": tokens[t], "examples": tok_files[t]} for t in TOK}

    # ---------- predicate audit over the JSON bundle ----------
    rejected_session, both_keys = [], []
    with tarfile.open(TAR) as t:
        bundle = {m.name: t.extractfile(m).read().decode("utf-8", "replace") for m in t.getmembers() if m.isfile()}

    def walk(o, fn):
        if isinstance(o, dict):
            if "session_id" in o and ("uuid" in o or "gpu_uuid" in o):
                rejected_session.append((fn, str(o.get("gpu_uuid") or o.get("uuid"))))
            if "gpu_uuid" in o and "uuid" in o:
                a = UUID_ANY.search(str(o["gpu_uuid"]))
                b = UUID_ANY.search(str(o["uuid"]))
                both_keys.append((fn, a.group(1).lower() if a else "", b.group(1).lower() if b else ""))
            for v in o.values():
                walk(v, fn)
        elif isinstance(o, list):
            for v in o:
                walk(v, fn)

    for fn, text in bundle.items():
        if fn.endswith(".json"):
            try:
                walk(json.loads(text), fn)
            except Exception:
                pass
    rs_uuids = {UUID_ANY.search(u).group(1).lower() for _, u in rejected_session if UUID_ANY.search(u)}
    out["predicate"] = {
        "session_objects_with_uuid": len(rejected_session),
        "their_uuids_that_are_gpu_candidates_in_B": len(rs_uuids & B),
        "objects_with_both_keys": len(both_keys),
        "both_keys_conflicts": sum(1 for _, a, b in both_keys if a != b),
    }
    # what branch introduced each UUID of A
    branch = defaultdict(set)
    for o in obs:
        if o["uuid"]:
            branch[o["uuid"]].add(o["kind"])
    only_generic = [u for u in A if branch[u] <= {"uuid_ref"}]
    out["predicate"]["uuids_only_from_uuid_ref_records"] = len(only_generic)

    # ---------- attribute conflicts ----------
    attrs = defaultdict(lambda: defaultdict(set))
    for o in obs:
        if not o["uuid"]:
            continue
        for k in ("name", "pci_bus", "sm_count", "total_memory", "cc", "pci_ext_device_id", "host", "driver"):
            if o[k] != "":
                attrs[o["uuid"]][k].add(o[k].strip())
    conflicts = {u: {k: sorted(v) for k, v in f.items() if len(v) > 1} for u, f in attrs.items()}
    conflicts = {u: c for u, c in conflicts.items() if c}
    out["conflicts"] = {"uuids_with_conflicting_attributes": len(conflicts), "examples": dict(list(conflicts.items())[:5])}

    # ---------- full PCI tuple ----------
    tuples = Counter()
    for fn, text in bundle.items():
        for m in BUS_FULL.finditer(text):
            tuples[(m.group(1).upper(), m.group(3), m.group(4))] += 1
    ncu_dom_dev = Counter()
    for fn, text in bundle.items():
        if fn.endswith(".csv") and "device__attribute_pci_domain_id" in text:
            rows = list(csv.reader(io.StringIO(text)))
            hdr = next((r for r in rows if r and r[0] == "ID"), None)
            if not hdr:
                continue
            for r in rows[rows.index(hdr) + 1:]:
                if len(r) == len(hdr):
                    d = dict(zip(hdr, r))
                    if d.get("device__attribute_pci_domain_id", "").isdigit():
                        ncu_dom_dev[(d["device__attribute_pci_domain_id"], d["device__attribute_pci_device_id"])] += 1
    out["pci"] = {"clock_lock_domain_device_function": {":".join(k): v for k, v in tuples.items()},
                  "nsight_domain_device": {":".join(k): v for k, v in ncu_dom_dev.items()}}

    # ---------- CSV link check ----------
    bus_by_uuid = {g["uuid"]: g["pci_buses"] for g in gpus}
    env_bus = defaultdict(set)
    for o in obs:
        if o["kind"] == "env_device" and o["pci_bus"]:
            env_bus[os.path.dirname(o["file"])].add((o["uuid"], o["pci_bus"]))
    agree = disagree = nobus = 0
    for o in obs:
        if o["kind"] == "ncu_device" and o["uuid"] and o["file"].startswith("kernel_wiki/"):
            eb = {b for u, b in env_bus.get(os.path.dirname(o["file"]), set()) if u == o["uuid"]}
            if not eb:
                nobus += 1
            elif o["pci_bus"] in eb:
                agree += 1
            else:
                disagree += 1
    out["csv_link"] = {"linked_nsight_rows": agree + disagree + nobus, "bus_agrees": agree,
                       "bus_disagrees": disagree, "no_env_bus": nobus}

    # ---------- persistence across tools and dates ----------
    tool_of = {"env_device": "benchmark env (torch/NVML)", "env_host": "scheduler env (host+uuid)",
               "ncu_device": "Nsight Compute", "smi_text": "nvidia-smi", "uuid_ref": "acceptance receipt",
               "text_only": "free text"}
    tools = defaultdict(set)
    dates = defaultdict(set)
    for o in obs:
        if o["uuid"]:
            tools[o["uuid"]].add(tool_of.get(o["kind"], o["kind"]))
            m = re.search(r"aka-[a-z-]+-(\d{8})", o["file"])
            if m and o["file"].startswith("kernel_wiki/"):
                dates[o["uuid"]].add("2026-10-21" if "validation-20261021" in o["file"] else m.group(1))
    multi_tool = [u for u in A if len(tools[u]) > 1]
    multi_date = [u for u in A if len(dates[u]) > 1]
    out["persistence"] = {"uuids_seen_by_2plus_tools": len(multi_tool), "uuids_in_2plus_snapshots": len(multi_date),
                          "tool_combinations": Counter("+".join(sorted(tools[u])) for u in A).most_common()}

    # ---------- copy-and-substitute test on Nsight payloads ----------
    payload = defaultdict(set)
    for fn, text in bundle.items():
        if fn.startswith("kernel_wiki/") and fn.endswith(".csv") and "device__attribute" in text:
            rows = list(csv.reader(io.StringIO(text)))
            hdr = next((r for r in rows if r and r[0] == "ID"), None)
            if not hdr:
                continue
            keep = [i for i, h in enumerate(hdr) if not h.startswith("device__attribute") and h not in ("ID", "Process ID", "Host Name")]
            body = [tuple(r[i] for i in keep) for r in rows[rows.index(hdr) + 1:] if len(r) == len(hdr)]
            h = hashlib.sha256(repr(body).encode()).hexdigest()
            payload[h].add(os.path.dirname(fn))
    out["copies"] = {"nsight_csv_payloads": len(payload),
                     "payloads_shared_by_different_folders": sum(1 for v in payload.values() if len(v) > 1)}

    # ---------- ledger ----------
    by = {g["uuid"]: g for g in gpus}
    conc = set()
    mj = json.load(open(os.path.join(RES, "model.json")))
    rows = []
    for u in sorted(A):
        g = by[u]
        f = attrs[u]
        direct = "3182" in f.get("pci_ext_device_id", set())
        arch = "10.3" in f.get("cc", set()) or "148" in f.get("sm_count", set())
        named = any("L20D" in n for n in f.get("name", set()))
        if direct:
            ev = "A: extended PCI id 0x3182 (B300 SXM6 AC)"
        elif arch:
            ev = "B: 148 SMs / CC 10.3"
        elif named:
            ev = "C: device name L20D"
        else:
            ev = "D: L20D benchmark folder only"
        rows.append({
            "uuid": u, "evidence_class": ev, "tools": "|".join(sorted(tools[u])), "snapshots": "|".join(sorted(dates[u])),
            "names": "|".join(sorted(f.get("name", ()))), "sm_counts": g["sm_counts"], "pci_buses": g["pci_buses"],
            "host": g["hosts"], "cluster": g["clusters"], "site_label": g["sites"],
            "n_source_files": g["n_files"], "conflicts": json.dumps(conflicts.get(u, {})) if u in conflicts else "",
        })
    with open(os.path.join(DER, "ledger.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    ev_counts = Counter(r["evidence_class"][0] for r in rows)
    # evidence class of the boards running at the peak-concurrency instant
    iv = {}
    for o in obs:
        if o["started_at"] and o["finished_at"] and o["file"].startswith("kernel_wiki/"):
            iv[(o["file"].split("/performance")[0], o["uuid"])] = (float(o["started_at"]), float(o["finished_at"]))
    t_pk = max((a for a, _ in iv.values()), key=lambda t: sum(1 for a, b in iv.values() if a <= t < b))
    peak_u = {u for (_, u), (a, b) in iv.items() if a <= t_pk < b}
    cls = {r["uuid"]: r["evidence_class"][0] for r in rows}
    out["concurrency_evidence"] = {"boards": len(peak_u), "with_direct_b300_pci_id": sum(cls[u] == "A" for u in peak_u)}
    cross = Counter((r["evidence_class"][0], r["site_label"] or "none") for r in rows)
    out["ledger"] = {"evidence_class_counts": dict(sorted(ev_counts.items())),
                     "evidence_x_site": {f"{a}/{b}": n for (a, b), n in sorted(cross.items())}}

    # ---------- inclusion hierarchy ----------
    u1030 = {o["uuid"] for o in obs if o["uuid"] and "aka-cuda-operators-20261030" in o["file"]}
    lvl = [
        ("All UUIDs extracted (pipelines A and B agree)", len(A)),
        ("In the 2026-10-30 wiki only (the post's scope)", len(u1030 & A)),
        ("With a device name, SM count or PCI id", sum(1 for r in rows if r["evidence_class"][0] in "ABC")),
        ("With 148 SMs / CC 10.3 or the B300 PCI id", sum(1 for r in rows if r["evidence_class"][0] in "AB")),
        ("With the B300 extended PCI id itself", ev_counts.get("A", 0)),
        ("With a host name in a named cluster", sum(1 for r in rows if r["host"])),
        ("Host in an Ulanqab (`wlcb`) cluster", sum(1 for r in rows if r["site_label"] == "wlcb")),
        ("Host in the `sh` cluster", sum(1 for r in rows if r["site_label"] == "sh")),
        ("Ulanqab host and 148 SMs / B300 PCI id", sum(1 for r in rows if r["site_label"] == "wlcb" and r["evidence_class"][0] in "AB")),
        ("Held by sessions running at the same instant (29 Oct, 03:34 UTC)", mj["concurrency"]["running_at_peak"]),
    ]
    with open(os.path.join(RES, "inclusion_hierarchy.md"), "w") as fh:
        fh.write("| Inclusion rule | Distinct B300 boards |\n|---|---:|\n")
        for k, v in lvl:
            fh.write(f"| {k} | {v} |\n")
    out["hierarchy"] = dict(lvl)

    json.dump(out, open(os.path.join(RES, "audit.json"), "w"), indent=1, ensure_ascii=False, default=list)
    pb = out["pipeline_b"]
    print(f"pipeline B: {pb['files_scanned']} files, {pb['uuid_strings']} UUID strings, {pb['gpu_candidates_B']} GPU candidates; "
          f"A={pb['A']} A&B={pb['A_and_B']} A-only={len(pb['A_only'])} B-only={len(pb['B_only'])}")
    print("  B-only:", pb["B_only_where"])
    print("  on GPU lines but not in A:", pb["on_gpu_lines_not_in_A"], pb["on_gpu_lines_not_in_A_contexts"])
    print("  A-only:", pb["A_only"])
    print("  non-GPU contexts:", pb["non_gpu_contexts_top"])
    print("tokens:", {t: v["files"] for t, v in out["tokens"].items()})
    print("predicate:", out["predicate"])
    print("conflicts:", out["conflicts"]["uuids_with_conflicting_attributes"])
    print("pci:", out["pci"])
    print("csv_link:", out["csv_link"])
    print("persistence:", out["persistence"])
    print("copies:", out["copies"])
    print("ledger:", out["ledger"])
    print("hierarchy:", out["hierarchy"])


if __name__ == "__main__":
    main()
