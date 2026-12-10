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

    expect = [
        (f"At least {fl['observed_uuids']} physically distinct", "observed UUIDs"),
        (f"{fl['mainland_site_attested']} of them are", "site-attested"),
        (f"({s['wlcb']} in Ulanqab", "Ulanqab"),
        (f"{s['sh']} in an `sh` cluster", "sh"),
        (f"{fl['servers_floor']} servers / {fl['installed_floor']} B300s", "installed floor"),
        (f"{r0(cap['chao1']['lo95'])}–{r0(cap['chao1']['hi95'])}", "Chao1 interval"),
        (f"{nmatch} of {len(rep)} checks match", "reproduction score"),
        (f"{nmatch}%2F{len(rep)}_match", "badge"),
        (f"All {ncu} Nsight Compute device records", "ncu records"),
        (f"{cap['draws']} GPU assignments across {cap['benchmarks']}", "draws/benchmarks"),
        (f"{cap['freq']['1']} boards were seen once, {cap['freq']['2']} twice, {cap['freq']['3']} three times", "freq"),
        (f"The {fl['with_bus']} boards with a PCI address", "with bus"),
        (f"eight different boards share bus\n`0x68`" if fl["pci_bus_counts"]["68"] == 8 else "@@", "bus 0x68"),
        (f"| **{fl['observed_uuids']}** (≥ {fl['installed_floor']} installed)", "class table B300"),
        (f"{s['wlcb']} Ulanqab, {s['sh']} `sh`, {s['unattributed']} not named", "class table sites"),
        (f"| **{len(set()) or gh.get('H200', {}).get('uuids', 0)}** |", "H200 uuids"),
        (f"| **{gh.get('GB200', {}).get('uuids', 0)}** |", "GB200 uuids"),
        (f"→ observations.csv ({len(obs)} rows)", "obs rows"),
        (f"⌈{fl['observed_uuids']}/8⌉ = {math.ceil(fl['observed_uuids'] / 8)} servers", "pigeonhole"),
        (f"(f₁ = {cap['freq']['1']})", "f1"),
        (f"(f₂ = {cap['freq']['2']})", "f2"),
        (f"= {fl['observed_uuids']} + {cap['freq']['1']}·{cap['freq']['1'] - 1} / {2 * (cap['freq']['2'] + 1)} ≈ {r0(cap['chao1']['point'])}", "chao formula"),
        (f"interval {r0(cap['chao1']['lo95'])}–{r0(cap['chao1']['hi95'])}", "chao CI"),
        (f"gives {r0(cap['uniform']['point'])} ({r0(cap['uniform']['lo95'])}–{r0(cap['uniform']['hi95'])})", "uniform"),
        (f"({r0(cap['gamma_cv0.5']['point'])} at CV 0.5, {r0(cap['gamma_cv1.0']['point'])} at CV 1.0)", "gamma"),
        (f"({cap['chapman']['n1']} and {cap['chapman']['n2']} boards, {cap['chapman']['m']} in common) gives {r0(cap['chapman']['point'])} ({r0(cap['chapman']['lo95'])}–{r0(cap['chapman']['hi95'])})", "chapman"),
        (f"{m['concurrency']['started_within_15s']} profiling jobs started within\n15 seconds on {m['concurrency']['started_within_15s']} different B300s, and all {m['concurrency']['peak_simultaneous']} were running", "concurrency"),
    ]
    for name, r in sens.items():
        key = {"Baseline": "| Baseline |",
               "Servers not fully populated / not 8-GPU": "| Servers not fully populated, or not 8-GPU |",
               "Only site-attested GPUs count as 'in China'": "| Only site-attested boards count as \"in China\" |",
               "'sh' is not a mainland site": "| `sh` is not a mainland site |",
               "Drop the 4 UUIDs that carry no device name / SM count": "| Drop the 4 UUIDs with no device name / SM count |",
               "Host-record benchmarks only": "| Host-record benchmarks only |",
               "Device-record benchmarks only": "| Device-record benchmarks only |",
               "Overlapping timed captures as one draw-without-replacement occasion": "| Overlapping timed captures as one draw (no repeats inside it) |",
               "Uniform pool (every GPU equally likely)": "| Uniform pool (all boards equally likely) |",
               "Unequal propensities, CV 0.5": "| Uneven use, CV 0.5 |",
               "Unequal propensities, CV 1.0": "| Uneven use, CV 1.0 |",
               "Two pipelines as independent samples (Chapman)": "| Two pipelines as independent samples (Chapman) |"}.get(name)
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
