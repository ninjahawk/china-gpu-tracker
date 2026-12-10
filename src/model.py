"""From the UUID census to a lower bound and a central estimate.

Reads data/derived/{observations,gpus,hosts}.csv (+ github_uuids.csv if present).
Writes results/model.json (every number the README quotes) and results/sensitivity.md.

Quantities
----------
1. Observed floor      distinct GPU UUIDs. A UUID is per physical board, so this
                       is a hard count of boards that existed and ran code.
2. Installed floor     the boards must sit in servers; with the 8-GPU servers the
                       same repositories document ("8 x B300 per machine"), the
                       observed boards need at least ceil(n/8) servers, and the
                       8-way PCI-bus collisions give a second, independent floor.
3. Pool estimate       the benchmark platform hands jobs GPUs from a shared pool.
                       How often the same UUID comes back is a capture-recapture
                       experiment: few repeats => a large pool. Estimators:
                         - Chao1 (bias-corrected): a lower-bound-type estimator that
                           stays valid when some GPUs are drawn more often than others;
                         - uniform-pool simulation (each benchmark draws its k GPUs
                           uniformly from N, no repeats within one benchmark);
                         - the same with unequal draw propensities (gamma, CV 0.5/1.0);
                         - Chapman two-source estimate (the two benchmark pipelines
                           as two independent samples).
"""
import csv
import json
import math
import os
import re
from collections import Counter, defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DER = os.path.join(ROOT, "data", "derived")
RES = os.path.join(ROOT, "results")
SEED = 20261210
GPUS_PER_SERVER = 8  # HGX B300: rtp-llm HANDOFF_BF16_20260925.md line 125 "每台8×B300"


def load():
    obs = list(csv.DictReader(open(os.path.join(DER, "observations.csv"))))
    gpus = list(csv.DictReader(open(os.path.join(DER, "gpus.csv"))))
    hosts = list(csv.DictReader(open(os.path.join(DER, "hosts.csv"))))
    return obs, gpus, hosts


def benchmark_of(path):
    m = re.search(r"aka-cuda-operators-20261030/operators/(.+?)/performance", path)
    return m.group(1) if m else None


def occasions(obs, kinds=None, drop=()):
    """benchmark -> set of UUIDs it ran on (one capture occasion per benchmark)."""
    occ = defaultdict(set)
    for o in obs:
        b = benchmark_of(o["file"])
        if b and o["uuid"] and o["uuid"] not in drop and (kinds is None or o["kind"] in kinds):
            occ[b].add(o["uuid"])
    return {b: s for b, s in occ.items() if s}


def freq(occ):
    c = Counter(u for s in occ.values() for u in s)
    return len(c), sum(len(s) for s in occ.values()), Counter(c.values())


def chao1(S, f):
    f1, f2 = f.get(1, 0), f.get(2, 0)
    est = S + f1 * (f1 - 1) / (2 * (f2 + 1))
    var = (f1 * (f1 - 1) / (2 * (f2 + 1)) + f1 * (2 * f1 - 1) ** 2 / (4 * (f2 + 1) ** 2)
           + f1 ** 2 * (f1 - 1) ** 2 * f2 / (4 * (f2 + 1) ** 4))
    T = est - S
    if T <= 0:
        return est, S, S
    C = math.exp(1.96 * math.sqrt(math.log(1 + var / T ** 2)))
    return est, S + T / C, S + T * C  # Chao (1987) log-normal interval


def sim_distinct(N, ks, reps, rng, cv=0.0):
    """Distinct GPUs seen when each benchmark draws ks[i] different GPUs from a pool of N."""
    seen = np.zeros((reps, N), dtype=bool)
    if cv > 0:
        w = rng.gamma(1 / cv ** 2, cv ** 2, size=(reps, N))
        cdf = np.cumsum(w, axis=1)
        cdf /= cdf[:, -1:]
    rows = np.arange(reps)
    for k in ks:
        need = np.ones(reps, dtype=bool)
        idx = np.zeros((reps, k), dtype=np.int64)
        while need.any():
            r = rows[need]
            if cv > 0:
                u = rng.random((len(r), k))
                draw = np.stack([np.searchsorted(cdf[i], u[j]) for j, i in enumerate(r)])
            else:
                draw = rng.integers(0, N, size=(len(r), k))
            idx[r] = np.minimum(draw, N - 1)
            s = np.sort(idx[r], axis=1)
            dup = (np.diff(s, axis=1) == 0).any(axis=1) if k > 1 else np.zeros(len(r), bool)
            need[r] = dup
        seen[rows[:, None], idx] = True
    return seen.sum(axis=1)


def pool_estimate(ks, S, rng, cv=0.0, reps=2000):
    """Moment estimate (median simulated S == observed S) and 95% inversion interval."""
    grid = sorted(set(np.unique(np.round(np.geomspace(max(S, 60), 6000, 70))).astype(int)))
    stats = []
    for N in grid:
        if N < max(ks):
            continue
        s = sim_distinct(N, ks, reps if cv == 0 else reps // 4, rng, cv)
        stats.append((N, float(np.median(s)), float(np.mean(s >= S)), float(np.mean(s <= S)), float(s.mean())))
    Ns = np.array([x[0] for x in stats])
    mean = np.array([x[4] for x in stats])
    point = float(np.interp(S, mean, Ns)) if mean.min() <= S <= mean.max() else float("nan")
    lo = min((N for N, _, pge, _, _ in stats if pge >= 0.025), default=float("nan"))
    hi = max((N for N, _, _, ple, _ in stats if ple >= 0.025), default=float("nan"))
    return {"point": point, "lo95": lo, "hi95": hi,
            "curve": [{"N": int(N), "mean_S": m} for N, _, _, _, m in stats]}


def chapman(n1, n2, m):
    N = (n1 + 1) * (n2 + 1) / (m + 1) - 1
    var = (n1 + 1) * (n2 + 1) * (n1 - m) * (n2 - m) / ((m + 1) ** 2 * (m + 2))
    # log-normal style interval on the unobserved part (Chao 1987, as for Chao1)
    S = n1 + n2 - m
    T = N - S
    C = math.exp(1.96 * math.sqrt(math.log(1 + var / T ** 2)))
    return N, S + T / C, S + T * C


def main():
    os.makedirs(RES, exist_ok=True)
    rng = np.random.default_rng(SEED)
    obs, gpus, hosts = load()
    out = {}

    # ---------------- floors ----------------
    S_all = len(gpus)
    site = Counter()
    for g in gpus:
        site[g["sites"] or "unattributed"] += 1
    bus = Counter(g["pci_buses"] for g in gpus if g["pci_buses"])
    clusters = Counter(g["clusters"] for g in gpus if g["clusters"])
    servers_pigeonhole = math.ceil(S_all / GPUS_PER_SERVER)
    servers_bus = max(bus.values())
    servers_cluster = sum(math.ceil(n / GPUS_PER_SERVER) for n in clusters.values())
    servers_floor = max(servers_pigeonhole, servers_bus, servers_cluster)
    out["floors"] = {
        "observed_uuids": S_all,
        "observed_by_site": dict(site),
        "observed_by_cluster": dict(clusters),
        "with_host": sum(1 for g in gpus if g["hosts"]),
        "with_bus": sum(1 for g in gpus if g["pci_buses"]),
        "pci_bus_counts": dict(sorted(bus.items())),
        "distinct_buses": len(bus),
        "servers_floor": servers_floor,
        "servers_floor_parts": {"pigeonhole": servers_pigeonhole, "max_same_bus": servers_bus,
                                "per_cluster_sum": servers_cluster},
        "installed_floor": servers_floor * GPUS_PER_SERVER,
        "mainland_site_attested": site.get("wlcb", 0) + site.get("sh", 0),
        "ulanqab_attested": site.get("wlcb", 0),
    }

    # ---------------- capture-recapture ----------------
    occ = occasions(obs)
    S, D, f = freq(occ)
    ks = [len(s) for s in occ.values()]
    ch = chao1(S, f)
    uni = pool_estimate(ks, S, rng)
    het05 = pool_estimate(ks, S, rng, cv=0.5)
    het10 = pool_estimate(ks, S, rng, cv=1.0)
    host_occ = occasions(obs, kinds={"env_host"})
    dev_occ = {b: s for b, s in occ.items() if b not in host_occ}
    n1 = len(set().union(*host_occ.values()))
    n2 = len(set().union(*dev_occ.values()))
    m = len(set().union(*host_occ.values()) & set().union(*dev_occ.values()))
    cp = chapman(n1, n2, m)
    out["capture"] = {
        "benchmarks": len(occ), "draws": D, "distinct": S, "repeat_draws": D - S,
        "freq": {str(k): v for k, v in sorted(f.items())},
        "chao1": {"point": ch[0], "lo95": ch[1], "hi95": ch[2]},
        "uniform": uni, "gamma_cv0.5": het05, "gamma_cv1.0": het10,
        "chapman": {"n1": n1, "n2": n2, "m": m, "point": cp[0], "lo95": cp[1], "hi95": cp[2]},
    }

    # concurrency: Nsight captures carry start/finish times; the scheduler cannot give one
    # board to two overlapping jobs, so the peak overlap is a floor on boards held at once
    iv = {}
    for o in obs:
        if o["started_at"] and o["finished_at"] and benchmark_of(o["file"]):
            iv[(benchmark_of(o["file"]), o["uuid"])] = (float(o["started_at"]), float(o["finished_at"]), o["uuid"])
    ev = sorted([(a, 1) for a, _, _ in iv.values()] + [(b, -1) for _, b, _ in iv.values()], key=lambda x: (x[0], x[1]))
    cur = peak = 0
    for _, d in ev:
        cur += d
        peak = max(peak, cur)
    starts = sorted(a for a, _, _ in iv.values())
    first_burst = sum(1 for a in starts if a - starts[0] <= 15)
    out["concurrency"] = {"timed_captures": len(iv), "distinct_boards": len({u for _, _, u in iv.values()}),
                          "peak_simultaneous": peak, "started_within_15s": first_burst,
                          "first_start_unix": starts[0], "last_finish_unix": max(b for _, b, _ in iv.values())}

    # variant: the timed captures overlap, i.e. they were drawn together without replacement;
    # treat them as one capture occasion instead of one per benchmark
    timed = defaultdict(set)
    for o in obs:
        b = benchmark_of(o["file"])
        if b and o["finished_at"]:
            timed[b].add(o["uuid"])
    occ_c = {b: s - timed.get(b, set()) for b, s in occ.items()}
    occ_c = {b: s for b, s in occ_c.items() if s}
    occ_c["timed-capture-batch"] = set().union(*timed.values())
    S_c, _, f_c = freq(occ_c)
    ch_c = chao1(S_c, f_c)
    uni_c = pool_estimate([len(s) for s in occ_c.values()], S_c, rng)
    out["capture"]["batch_as_one_occasion"] = {"chao1": ch_c[0], "chao1_lo95": ch_c[1], "chao1_hi95": ch_c[2],
                                               "uniform": uni_c["point"], "freq": {str(k): v for k, v in sorted(f_c.items())}}

    # central estimate = Chao1; range = widest of the 95% intervals of the defensible estimators
    lo = min(ch[1], uni["lo95"])
    hi = max(ch[2], uni["hi95"])
    out["central"] = {"estimator": "Chao1 (bias-corrected)", "point": ch[0], "lo95": lo, "hi95": hi}

    # ---------------- sensitivity ----------------
    rows = []

    def row(name, floor, est, note):
        rows.append({"assumption": name, "floor": floor, "central": est, "note": note})

    row("Baseline", out["floors"]["installed_floor"], ch[0], "87 UUIDs, 8-GPU servers, Chao1 over 44 benchmarks")
    row("Servers not fully populated / not 8-GPU", S_all, ch[0], "installed floor falls back to the observed count")
    row("Only site-attested GPUs count as 'in China'", out["floors"]["mainland_site_attested"], None,
        "40 Ulanqab + 8 'sh' pods; the other 39 share the platform but name no site")
    row("'sh' is not a mainland site", out["floors"]["ulanqab_attested"], None, "Ulanqab only (site code na130 confirmed)")
    drop4 = {g["uuid"] for g in gpus if not g["names"] and not g["sm_counts"]}
    occ4 = occasions(obs, drop=drop4)
    S4, _, f4 = freq(occ4)
    row("Drop the 4 UUIDs that carry no device name / SM count",
        max(math.ceil(S4 / GPUS_PER_SERVER), servers_bus) * GPUS_PER_SERVER,
        chao1(S4, f4)[0], f"{S4} UUIDs remain")
    S_h, _, f_h = freq(host_occ)
    row("Host-record benchmarks only", None, chao1(S_h, f_h)[0], f"{S_h} UUIDs, freq {dict(f_h)}")
    S_d, _, f_d = freq(dev_occ)
    row("Device-record benchmarks only", None, chao1(S_d, f_d)[0], f"{S_d} UUIDs, freq {dict(f_d)}")
    row("Overlapping timed captures as one draw-without-replacement occasion", None, ch_c[0],
        f"Chao1 95%: {ch_c[1]:.0f}-{ch_c[2]:.0f}; uniform-pool simulation {uni_c['point']:.0f}")
    row("Uniform pool (every GPU equally likely)", None, uni["point"], f"95%: {uni['lo95']:.0f}-{uni['hi95']:.0f}")
    row("Unequal propensities, CV 0.5", None, het05["point"], f"95%: {het05['lo95']:.0f}-{het05['hi95']:.0f}")
    row("Unequal propensities, CV 1.0", None, het10["point"], f"95%: {het10['lo95']:.0f}-{het10['hi95']:.0f}")
    row("Two pipelines as independent samples (Chapman)", None, cp[0], f"n1={n1}, n2={n2}, overlap={m}")
    out["sensitivity"] = rows

    # ---------------- documented counts (other classes; not UUID-based) ----------------
    out["documented"] = [
        {"class": "B300", "label": "L20D", "count": 16, "source": "rtp-llm HANDOFF_BF16_20260925.md:125 (machines 144/145, 8xB300 each)", "site": "not stated"},
        {"class": "B200", "label": "L20C", "count": 8, "source": "rtp-llm docs/glm53_decode_optimization_20261104.md:3 (L20C 8 cards)", "site": "not stated"},
        {"class": "GB200", "label": "L20A", "count": 32, "source": "gc-moe docs/sm100/gb200_gc_moe.md:17 (32 x GB200)", "site": "not stated"},
        {"class": "H100", "label": "L20Z", "count": 8, "source": "gc-moe docs/sm90/h100_gc_moe.md:14 (8 x L20Z)", "site": "not stated"},
    ]

    # ---------------- GitHub issue census (if run) ----------------
    gh = os.path.join(DER, "github_uuids.csv")
    if os.path.exists(gh):
        rows_gh = list(csv.DictReader(open(gh)))
        by = defaultdict(set)
        repos = defaultdict(set)
        for r in rows_gh:
            if r["class"]:
                by[r["class"]].add(r["uuid"])
                repos[r["class"]].add(r["repo"])
        ks_uuids = {g["uuid"] for g in gpus}
        out["github"] = {c: {"uuids": len(s), "repos": len(repos[c]),
                             "overlap_with_kernelschema": len(s & ks_uuids)} for c, s in sorted(by.items())}

    json.dump(out, open(os.path.join(RES, "model.json"), "w"), indent=1, default=float)

    with open(os.path.join(RES, "sensitivity.md"), "w") as fh:
        fh.write("| Assumption changed | Hard floor | Central (pool) | Note |\n|---|---:|---:|---|\n")
        for r in rows:
            fl = "" if r["floor"] is None else f"{r['floor']}"
            ce = "" if r["central"] is None else f"{r['central']:.0f}"
            fh.write(f"| {r['assumption']} | {fl} | {ce} | {r['note']} |\n")

    fl = out["floors"]
    print(f"observed {fl['observed_uuids']} UUIDs; sites {fl['observed_by_site']}; buses {fl['pci_bus_counts']}")
    print(f"servers >= {fl['servers_floor']} {fl['servers_floor_parts']} -> installed floor {fl['installed_floor']}")
    c = out["capture"]
    print(f"capture: {c['benchmarks']} benchmarks, {c['draws']} draws, {c['distinct']} distinct, freq {c['freq']}")
    print(f"  chao1 {ch[0]:.0f} ({ch[1]:.0f}-{ch[2]:.0f}); uniform {uni['point']:.0f} ({uni['lo95']}-{uni['hi95']}); "
          f"cv0.5 {het05['point']:.0f}; cv1.0 {het10['point']:.0f}; chapman {cp[0]:.0f} ({cp[1]:.0f}-{cp[2]:.0f})")
    print(f"central {out['central']}")
    print(f"concurrency {out['concurrency']}; batch variant chao1 {ch_c[0]:.0f}, uniform {uni_c['point']:.0f}")
    if "github" in out:
        print("github:", out["github"])


if __name__ == "__main__":
    main()
