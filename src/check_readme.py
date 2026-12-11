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
    au_h = json.load(open(os.path.join(ROOT, "results", "audit.json")))["hierarchy"]
    ce = m["central"]
    gh_h200 = gh.get("H200", {})
    ncu = sum(o["kind"] == "ncu_device" and o["file"].startswith("kernel_wiki/") for o in obs)
    u1030 = len({o["uuid"] for o in obs if o["uuid"] and "aka-cuda-operators-20261030" in o["file"]})
    q1, q2, M, S = cap["freq"]["1"], cap["freq"]["2"], cap["occasions"], cap["distinct"]
    expect = [
        (f"At least {fl['observed_uuids']} physically distinct", "observed UUIDs"),
        (f"at least {fl['servers_floor']} servers\n> ({fl['installed_floor']} B300s)", "installed floor"),
        (f"about {r0(cap['chao2']['point'])} B300s (95% interval {r0(cap['chao2']['lo95'])}–{r0(cap['chao2']['hi95'])})", "headline pool"),
        (f"give {r0(ce['point_min'])} to {r0(ce['point_max'])}.", "headline range"),
        (f"the pool is nearer {round(cap['gamma_cv1.0']['point'], -1):.0f}.", "headline upside"),
        (f"**{s['wlcb']} of them sit in clusters Alibaba's own site codes place in Ulanqab**, Inner Mongolia, and {s['sh']}\n> more", "headline sites"),
        (f"66 with\n> B300-level hardware data in the records, 20 more by the L20D name, 4 by benchmark context only." if (au_h.get("With 148 SMs / CC 10.3 or the B300 PCI id"), au_h.get("With a device name, SM count or PCI id"), fl["observed_uuids"]) == (66, 86, 90) else "@@", "headline ladder"),
        (f"{m['concurrency']['running_at_peak']} were held by concurrently running\n> profiling sessions", "headline concurrency"),
        (f"all {fl['linking_boards']} boards seen both with\nand without a host name are in Ulanqab clusters" if fl["linking_board_sites"] == {"wlcb": fl["linking_boards"]} else "@@", "linking"),
        (f"moves Chao2 to between\n{r0(min(x['point'] for x in v.values()))} and {r0(max(x['point'] for x in v.values()))}.", "variant range"),
        (f"{nmatch} of {len(rep)} checks match", "reproduction score"),
        (f"{nmatch}%2F{len(rep)}_match", "badge"),
        (f"All {ncu} Nsight Compute device records", "ncu records"),
        (f"{cap['draws']} run–board pairs across {M}\nbenchmark runs ({cap['occasions_1030']} in the 2026-10-30 wiki, {cap['occasions_1021']} validation runs", "draws/occasions"),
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
        (f"gives {r0(cap['uniform']['point'])} (95% interval {r0(cap['uniform']['lo95'])}–{r0(cap['uniform']['hi95'])})", "uniform"),
        (f"({r0(cap['gamma_cv1.0']['point'])} at CV 1.0)", "cv1.0"),
        (f"independent samples ({r0(cap['chapman']['point'])})", "chapman"),
        (f"{m['concurrency']['started_within_15s']} profiling jobs started within\n15 seconds on {m['concurrency']['started_within_15s']} different B300s, and all {m['concurrency']['peak_simultaneous']} profiler processes held their board", "concurrency"),
        (f"On 29 October {m['concurrency']['running_at_peak']}\nNsight profiles ran on {m['concurrency']['running_at_peak']} boards at the same moment", "concurrency 2"),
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
               f"{m['concurrency']['running_at_peak']} simultaneously running Nsight captures as one occasion":
                   f"| {m['concurrency']['running_at_peak']} simultaneously running Nsight captures as one occasion |",
               "10-21 validation runs as one occasion": "| 10-21 validation runs as one occasion |",
               "Both of the above": "| Both of the above |",
               "Uniform pool, simulated benchmark design": "| Uniform pool, simulated run design |",
               "Uneven use across boards, CV 0.5": "| Uneven use across boards, CV 0.5 |",
               "Uneven use across boards, CV 1.0 (upper-side scenario)": "| Uneven use across boards, CV 1.0 (upper side) |",
               "Two pipelines as independent samples, Chapman (upper-side scenario)": "| Two pipelines as independent samples, Chapman (upper side) |"}.get(name)
        if key is None:
            expect.append((f"<sensitivity row '{name}' has no README mapping>", "sensitivity"))
            continue
        fl_ = "–" if r["floor"] is None else str(r["floor"])
        ce = "–" if r["central"] is None else r0(r["central"])
        expect.append((f"{key} {fl_} | {ce} |", f"sensitivity: {name}"))

    au = json.load(open(os.path.join(ROOT, "results", "audit.json")))
    for line in open(os.path.join(ROOT, "results", "inclusion_hierarchy.md")).read().splitlines():
        expect.append((line, "inclusion hierarchy row"))
    pb = au["pipeline_b"]
    expect += [
        (f"all {pb['files_scanned']:,}\n  tracked files of the snapshot ({pb['uuid_strings']:,} distinct strings)", "pipeline B scope"),
        (f"finds exactly the same {pb['A_and_B']} GPU UUIDs" if not pb["A_only"] and not pb["B_only"] else "@@", "pipeline B agreement"),
        (f"{au['persistence']['uuids_seen_by_2plus_tools']} boards are read by two or more different tools", "persistence tools"),
        (f"and {au['persistence']['uuids_in_2plus_snapshots']} boards reappear eight days apart", "persistence dates"),
        (f"All {au['csv_link']['bus_agrees']} Nsight records attached to a UUID" if au["csv_link"]["bus_disagrees"] == 0 else "@@", "csv link"),
        (f"The {au['copies']['nsight_csv_payloads']} Nsight measurement payloads are all different" if au["copies"]["payloads_shared_by_different_folders"] == 0 else "@@", "copies"),
        (f"Each of those {au['concurrency_evidence']['boards']}\nreports the B300's own PCI ID directly." if au["concurrency_evidence"]["boards"] == au["concurrency_evidence"]["with_direct_b300_pci_id"] else "@@", "concurrency evidence"),
        ("No UUID\n  has two PCI addresses" if au["conflicts"]["uuids_with_conflicting_attributes"] == 0 else "@@", "conflicts"),
    ]
    bad = [(frag, what) for frag, what in expect if frag not in readme]
    print(f"README check: {len(expect) - len(bad)}/{len(expect)} numbers match the script output")
    for frag, what in bad:
        print(f"  MISSING [{what}]: {frag!r}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
