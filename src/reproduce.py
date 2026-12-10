"""Check every factual claim of the post against our own copy of the public data.

Writes results/reproduction.md (table) and results/reproduction.json.
Each check states the post's claim, the value we measure, and MATCH / DIFFERS / NOT FOUND.
"""
import csv
import html
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EV = os.path.join(ROOT, "data", "raw", "evidence")
DER = os.path.join(ROOT, "data", "derived")
RES = os.path.join(ROOT, "results")


def text_of_html(p):
    t = open(p, encoding="utf-8", errors="replace").read()
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t)


def read(rel):
    return open(os.path.join(EV, rel), encoding="utf-8", errors="replace").read()


def main():
    os.makedirs(RES, exist_ok=True)
    obs = list(csv.DictReader(open(os.path.join(DER, "observations.csv"))))
    gpus = list(csv.DictReader(open(os.path.join(DER, "gpus.csv"))))
    hosts = list(csv.DictReader(open(os.path.join(DER, "hosts.csv"))))
    checks = []

    def add(cid, claim, ours, ok, source):
        checks.append({"id": cid, "claim": claim, "ours": ours,
                       "status": ok if isinstance(ok, str) else ("MATCH" if ok else "DIFFERS"),
                       "source": source})

    # --- 1. what an L20D is -------------------------------------------------------------
    # only the original wiki tree; schema_discussion/ etc. hold byte-identical copies
    ncu = [o for o in obs if o["kind"] == "ncu_device" and o["file"].startswith("kernel_wiki/")]
    sig = Counter((o["name"], o["cc"], o["sm_count"], o["total_memory"], o["pci_device_id"],
                   o["pci_subsys_id"], o["pci_ext_device_id"]) for o in ncu)
    (name, cc, sms, mem, dev, sub, ext), n = sig.most_common(1)[0]
    add("L20D-signature",
        "L20D reports CC 10.3, 148 SMs, 287,428,771,840 B, PCI id 0x26BA10DE / subsystem 0x1957, extended id 0x3182",
        f"{len(ncu)} ncu device records, {len(sig)} distinct signature(s): {name}, CC {cc}, {sms} SMs, "
        f"{int(mem):,} B, id 0x{dev}, subsys 0x{sub[:4]}, ext 0x{ext}",
        len(sig) == 1 and cc == "10.3" and sms == "148" and mem == "287428771840"
        and dev == "26BA10DE" and sub.startswith("1957") and ext == "3182",
        "KernelSchema ncu/*.csv")

    chips = text_of_html(os.path.join(EV, "nvidia_supportedchips_580.105.08.html"))
    m_ext = re.search(r"(NVIDIA [A-Z0-9 ]+?) 3182 10DE", chips)
    m_l20 = re.findall(r"(NVIDIA L20) 26BA 10DE (\w{4})", chips)
    add("ext-id-3182", "Extended device id 0x3182 is the B300 SXM6 AC in NVIDIA's driver 580.105.08 chip list",
        f"0x3182 -> '{m_ext.group(1) if m_ext else None}'; 0x26BA -> {sorted(set(x[0] + ' (subsys ' + x[1] + ')' for x in m_l20))}",
        bool(m_ext and "B300" in m_ext.group(1)) and any(x[1] == "1957" for x in m_l20),
        "download.nvidia.com .../580.105.08/README/supportedchips.html")

    cg = text_of_html(os.path.join(EV, "nvidia_cuda_gpus.html"))
    m_cc = re.search(r" 10\.3 (NVIDIA .+?) 10\.0 ", cg)
    add("cc-10.3", "Compute capability 10.3 = GB300 / B300",
        f"NVIDIA table row 10.3: '{m_cc.group(1).strip() if m_cc else None}'",
        bool(m_cc and "B300" in m_cc.group(1)), "developer.nvidia.com/cuda/gpus")

    # memory bandwidth footnote: memory clock x bus width
    csvs = [o for o in obs if o["kind"] == "ncu_device"]
    # pull the two raw attributes again from one file in the bundle
    import tarfile, io
    with tarfile.open(os.path.join(EV, "kernelschema_gpu_records.tar.gz")) as t:
        raw = t.extractfile(csvs[0]["file"]).read().decode()
    rows = list(csv.reader(io.StringIO(raw)))
    hdr = next(r for r in rows if r and r[0] == "ID")
    a = next(d for d in (dict(zip(hdr, r)) for r in rows[rows.index(hdr) + 1:] if len(r) == len(hdr))
             if d.get("device__attribute_max_mem_frequency_khz", "").isdigit())
    bw = int(a["device__attribute_max_mem_frequency_khz"]) * 1e3 * 2 * int(a["device__attribute_global_memory_bus_width"]) / 8 / 1e9
    add("mem-bw", "Memory clock x bus width = 7672 GB/s (above the 6500 GB/s cap)",
        f"{int(a['device__attribute_max_mem_frequency_khz'])/1e6:.3f} GHz x 2 (DDR) x {a['device__attribute_global_memory_bus_width']} bit / 8 = {bw:.0f} GB/s",
        round(bw) == 7672, "KernelSchema ncu csv")

    # --- 2. the specific UUID walk-through ---------------------------------------------------
    U = "153af237-eab4-3b61-87cb-7efbcd4c48d5"
    g = next((r for r in gpus if r["uuid"] == U), None)
    add("uuid-153af237-bus", "UUID 153af237-... sits at PCI 0000:EB:00.0 and is an L20D",
        f"buses={g['pci_buses']}, names={g['names']}" if g else "UUID not found",
        bool(g) and g["pci_buses"] == "EB" and "L20D" in g["names"], "KernelSchema result.json + 0.csv")
    add("uuid-153af237-host", "Searching the UUID gives host agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694",
        f"hosts={g['hosts']}" if g else "UUID not found",
        bool(g) and g["hosts"] == "agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694",
        "KernelSchema SUMMARY/ACCEPTANCE.json")

    # --- 3. census size ------------------------------------------------------------------------
    ncu_dirs = {os.path.dirname(o["file"]) for o in ncu}
    ts = {(o["file"], o["uuid"]) for o in obs if o["finished_at"] and o["file"].startswith("kernel_wiki/")}
    u1030 = {o["uuid"] for o in obs if o["uuid"] and "aka-cuda-operators-20261030" in o["file"]}
    extra = {g["uuid"] for g in gpus} - u1030
    add("n-uuids", "87 different GPU UUIDs (in the 2026-10-30 kernel wiki)",
        f"{len(u1030)} distinct UUIDs in the 2026-10-30 wiki; {len(extra)} more appear only in nvidia-smi "
        f"output of the 2026-10-21 validation runs, for {len(gpus)} in the whole snapshot",
        len(u1030) == 87, "data/derived/observations.csv")
    n1030 = sum(1 for d in ncu_dirs if "20261030" in d)
    add("n-captures", "20 profile captures",
        f"{n1030} Nsight capture folders in the 2026-10-30 wiki (plus {len(ncu_dirs) - n1030} in the 2026-10-19 wiki); "
        f"{len(ts)} of them carry start/finish timestamps",
        n1030 == 20, "KernelSchema ncu folders")
    labels = Counter(r["gpu_label"] for r in hosts)
    clusters = Counter(r["cluster"] for r in hosts)
    add("all-l20d", "All hosts are L20D-labelled Agate pods",
        f"host labels: {dict(labels)}; clusters: {dict(clusters)}",
        set(labels) == {"l20d"}, "data/derived/hosts.csv")
    nonl20d = [r for r in gpus if r["names"] and r["names"] != "NVIDIA L20D"]
    non148 = [r for r in gpus if r["sm_counts"] and r["sm_counts"] != "148"]
    add("all-b300-class", "Every GPU with a name or SM count is an L20D / 148-SM part",
        f"{len(nonl20d)} with another name, {len(non148)} with another SM count; "
        f"{sum(1 for r in gpus if not r['names'] and not r['sm_counts'])} UUIDs carry neither",
        not nonl20d and not non148, "data/derived/gpus.csv")

    # --- 4. documentary claims ----------------------------------------------------------------
    hand = read("rtp-llm/e140b0a3d0/example/k3/main_migration/HANDOFF_BF16_20260925.md").splitlines()
    add("handoff-125", "HANDOFF_BF16_20260925.md line 125: machines 144/145, each 8xB300; L20D is not an L20",
        hand[124].strip(), "8×B300" in hand[124] and "L20D" in hand[124], "rtp-llm@e140b0a")
    opt = read("atrex-kernel-agent/ac16c190e5/orchestrator/optimize.py")
    m = re.search(r"DESENSITIZED \(e\.g\. a B300 reporting as 'L20D'\)", opt)
    add("atrex-docstring", "atrex detect_arch(): B300 reporting as L20D is 'DESENSITIZED'",
        m.group(0) if m else "not found", bool(m), "atrex-kernel-agent@ac16c19 orchestrator/optimize.py")
    whale = read("rtp-llm/cbccbf6103/rtp_llm/flexlb/tools/whale_mock/README.md")
    m = re.search(r"[^\n]*l20d_wlcb_zhipu[^\n]*", whale)
    add("glm-wlcb", "GLM-5.3 calibration for WLCB l20d_wlcb_zhipu", m.group(0).strip() if m else "not found",
        bool(m), "rtp-llm@cbccbf6 whale_mock/README.md")
    jit = read("rtp-llm/fda7e789dc/docs/remote_jit_cache_warmup_comparison.md")
    m = re.search(r"asi_wlcb_ai_infra_lj_01[^\)\s]*", jit)
    add("dashboard-na130", "Dashboard asi_wlcb_ai_infra_lj_01, deployment under site code na130",
        (m.group(0)[:160] + "...") if m else "not found", bool(m and "na130" in m.group(0)),
        "rtp-llm@fda7e78 docs/remote_jit_cache_warmup_comparison.md")
    ali = text_of_html(os.path.join(EV, "aliyun_regional_name_change.html"))
    m = re.search(r"cn-wulanchabu-na130-a01 .{0,40}", ali)
    add("na130-ulanqab", "Site code na130 = Ulanqab (Alibaba region table)",
        m.group(0) if m else "not found", bool(m and ("乌兰察布" in m.group(0) or "Ulanqab" in m.group(0))),
        "help.aliyun.com regional-name-change-announcement")
    glm = read("rtp-llm/bddcc05f8e/docs/glm53_decode_optimization_20261104.md").splitlines()
    add("l20c-b200", "L20C = CC 10.0 / 148 SM part (B200 class)", glm[2].strip(),
        "L20C" in glm[2] and "10.0" in glm[2] and "148" in glm[2], "rtp-llm@bddcc05 docs/glm53_decode_optimization_20261104.md")
    gb = read("gc-moe/740d1f9d2b/docs/sm100/gb200_gc_moe.md")
    m = re.search(r"[^\n]*L20A[^\n]*", gb)
    add("l20a-gb200", "L20A = GB200", m.group(0).strip()[:160] if m else "not found", bool(m and "GB200" in m.group(0)),
        "gc-moe docs/sm100/gb200_gc_moe.md")
    h1 = read("gc-moe/740d1f9d2b/docs/sm90/h100_gc_moe.md")
    m = re.search(r"[^\n]*L20Z[^\n]*132 SM[^\n]*", h1)
    add("l20z-h100", "L20Z = H100", m.group(0).strip() if m else "not found", bool(m), "gc-moe docs/sm90/h100_gc_moe.md")
    add("trace-file", "Sep-28 PyTorch trace in rtp-llm shows L20D with CC 10.3, 287.4 GB, 148 SMs",
        "trace path is not present in any rtp-llm commit we could locate (the k3 handoff tree was removed); "
        f"the same properties are read directly from the {len(ncu)} Nsight device records above",
        "NOT FOUND", "rtp-llm")

    json.dump(checks, open(os.path.join(RES, "reproduction.json"), "w"), indent=1, ensure_ascii=False)
    with open(os.path.join(RES, "reproduction.md"), "w") as f:
        f.write("| # | Claim in the post | What our run finds | Status |\n|---|---|---|---|\n")
        for i, c in enumerate(checks, 1):
            ours = c["ours"].replace("|", "\\|").replace("\n", " ")
            f.write(f"| {i} | {c['claim']} | {ours} | **{c['status']}** |\n")
    st = Counter(c["status"] for c in checks)
    print("reproduction:", dict(st))
    for c in checks:
        print(f"  [{c['status']}] {c['id']}: {c['ours'][:150]}")


if __name__ == "__main__":
    main()
