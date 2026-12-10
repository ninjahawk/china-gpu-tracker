"""Fail if any number quoted in README.md disagrees with the script outputs.

Each entry pairs a literal README fragment with the value recomputed from
results/*.json and data/derived/*.csv. Fragments are built from the computed
values, so a changed result makes the fragment disappear from the README and the
check fails until the prose is updated.
"""
import csv
import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
    m = json.load(open(os.path.join(ROOT, "results", "model.json")))
    rep = json.load(open(os.path.join(ROOT, "results", "reproduction.json")))
    obs = list(csv.DictReader(open(os.path.join(ROOT, "data", "derived", "observations.csv"))))
    fl, cap = m["floors"], m["capture"]
    r0 = lambda x: f"{x:.0f}"
    nmatch = sum(c["status"] == "MATCH" for c in rep)
    ncu = sum(o["kind"] == "ncu_device" for o in obs)
    s = fl["observed_by_site"]
    sens = {r["assumption"]: r for r in m["sensitivity"]}
    gh = m.get("github", {})

    v = cap["dependence_variants"]
    ce = m["central"]
    gh_h200 = gh.get("H200", {})
    ncu = sum(o["kind"] == "ncu_device" and o["file"].startswith("kernel_wiki/") for o in obs)
    u1030 = len({o["uuid"] for o in obs if o["uuid"] and "aka-cuda-operators-20261030" in o["file"]})
    q1, q2, M, S = cap["freq"]["1"], cap["freq"]["2"], cap["occasions"], cap["distinct"]
    expect = [
        (f"At least {fl['observed_uuids']} physically distinct", "observed UUIDs"),
        (f"{fl['mainland_site_attested']} of them are", "site-attested"),
        (f"({s['wlcb']} in Ulanqab", "Ulanqab"),
        (f"{s['sh']} in an `sh` cluster", "sh"),
        (f"{fl['servers_floor']} servers / {fl['installed_floor']} B300s", "installed floor"),
        (f"about {r0(cap['chao2']['point'])} B300s (95% interval {r0(cap['chao2']['lo95'])}–{r0(cap['chao2']['hi95'])})", "headline pool"),
        (f"between {r0(ce['point_min'])} and {r0(ce['point_max'])} (widest interval {r0(ce['lo95'])}–{r0(ce['hi95'])})", "headline range"),
        (f"{nmatch} of {len(rep)} checks match", "reproduction score"),
        (f"{nmatch}%2F{len(rep)}_match", "badge"),
        (f"All {ncu} Nsight Compute device records", "ncu records"),
        (f"{cap['draws']} GPU assignments across {M}\nbenchmark runs ({cap['occasions_1030']} in the 2026-10-30 wiki, {cap['occasions_1021']} validation runs", "draws/occasions"),
        (f"landed on {S} different\nUUIDs; {q1} boards were seen in one run, {q2} in two, {cap['freq']['3']} in three", "freq"),
        (f"The {fl['with_bus']} boards with a PCI address", "with bus"),
        ("eight different boards share bus\n`0x68`" if fl["pci_bus_counts"]["68"] == 8 else "@@", "bus 0x68"),
        (f"| **{fl['observed_uuids']}** (≥ {fl['installed_floor']} installed)", "class table B300"),
        (f"{s['wlcb']} Ulanqab, {s['sh']} `sh`, {s['unattributed']} not named", "class table sites"),
        (f"| **{gh_h200.get('uuids', 0)}** | {gh_h200.get('posts', 0)} public issues / PRs in {gh_h200.get('repos', 0)} repositories", "H200 row"),
        (f"{m.get('github_true_name_only', 0)} GB200 UUIDs in a public issue", "GB200 true-name"),
        (f"→ observations.csv ({len(obs)} rows) → gpus.csv ({fl['observed_uuids']} UUIDs) → hosts.csv ({len({o['host'] for o in obs if o['host']})} pods)", "obs rows"),
        (f"⌈{fl['observed_uuids']}/8⌉ = {math.ceil(fl['observed_uuids'] / 8)} servers", "pigeonhole"),
        (f"The binding constraint is {fl['servers_floor']} servers, so at least {fl['installed_floor']}", "binding"),
        (f"each of the {M} runs as a capture occasion", "occasions"),
        (f"(Q₁ = {q1})", "Q1"), (f"(Q₂ = {q2})", "Q2"),
        (f"= {S} + ({M - 1}/{M}) · {q1}·{q1 - 1} / {2 * (q2 + 1)} ≈ {r0(cap['chao2']['point'])}", "chao2 formula"),
        (f"interval {r0(cap['chao2']['lo95'])}–{r0(cap['chao2']['hi95'])}. With", "chao2 CI"),
        (f"one occasion ({r0(min(x['point'] for x in v.values()))} to {r0(max(x['point'] for x in v.values()))})", "variant range"),
        (f"from N ({r0(cap['uniform']['point'])},\n95% interval {r0(cap['uniform']['lo95'])}–{r0(cap['uniform']['hi95'])})", "uniform"),
        (f"({r0(cap['gamma_cv1.0']['point'])} at CV 1.0)", "cv1.0"),
        (f"independent samples ({r0(cap['chapman']['point'])})", "chapman"),
        (f"{m['concurrency']['started_within_15s']} profiling jobs started within\n15 seconds on {m['concurrency']['started_within_15s']} different B300s, and all {m['concurrency']['peak_simultaneous']} were running", "concurrency"),
        (f"(16 started within 15 seconds)" if m["concurrency"]["started_within_15s"] == 16 else "@@", "concurrency 2"),
        (f"the 87 UUIDs of the 2026-10-30 wiki" if u1030 == 87 else "@@", "u1030"),
        (f"**{fl['observed_uuids'] - u1030} more B300 UUIDs**" if fl['observed_uuids'] - u1030 == 3 else "@@", "extra"),
        (f"Including them gives {fl['observed_uuids']}.", "total"),
        (f"The {fl['observed_uuids']} is wrong only if", "floor wrong"),
        (f"make {r0(cap['chao2']['point'])} an underestimate", "limitations"),
        (f"from the {ncu} Nsight records instead", "ncu 2"),
    ]
    for name, r in sens.items():
        key = {"Baseline": "| Baseline |",
               "Servers not fully populated / not 8-GPU": "| Servers not fully populated, or not 8-GPU |",
               "Only site-attested GPUs count as 'in China'": "| Only site-attested boards count as \"in China\" |",
               "'sh' is not a mainland site": "| `sh` is not a mainland site |",
               "Drop the 4 UUIDs that carry no device name / SM count": "| Drop the 4 UUIDs with no device name / SM count |",
               "Host-record benchmarks only": "| Host-record benchmarks only |",
               "Device-record benchmarks only": "| Device-record benchmarks only |",
               "Overlapping timed captures as one occasion": "| Overlapping timed captures as one occasion |",
               "Whole 10-29 Nsight batch (both arms) as one occasion": "| Whole 10-29 Nsight batch (both arms) as one occasion |",
               "10-21 validation runs as one occasion": "| 10-21 validation runs as one occasion |",
               "Both batches as one occasion each": "| Both batches as one occasion each |",
               "Uniform pool, simulated benchmark design": "| Uniform pool, simulated run design |",
               "Uneven use across boards, CV 0.5 (upper-side scenario)": "| Uneven use across boards, CV 0.5 (upper side) |",
               "Uneven use across boards, CV 1.0 (upper-side scenario)": "| Uneven use across boards, CV 1.0 (upper side) |",
               "Two pipelines as independent samples, Chapman (upper-side scenario)": "| Two pipelines as independent samples, Chapman (upper side) |"}.get(name)
        if key is None:
            expect.append((f"<sensitivity row '{name}' has no README mapping>", "sensitivity"))
            continue
        fl_ = "–" if r["floor"] is None else str(r["floor"])
        ce = "–" if r["central"] is None else r0(r["central"])
        expect.append((f"{key} {fl_} | {ce} |", f"sensitivity: {name}"))

    bad = [(frag, what) for frag, what in expect if frag not in readme]
    print(f"README check: {len(expect) - len(bad)}/{len(expect)} numbers match the script output")
    for frag, what in bad:
        print(f"  MISSING [{what}]: {frag!r}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
