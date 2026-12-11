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
                         - Chao2 (bias-corrected, incidence form): with independent
                           occasions it is a lower-bound-type estimator under unequal
                           draw rates; negatively dependent draws (batches) push it up;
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
    """Capture occasion a file belongs to, or None. Only the original wiki tree counts
    (schema_discussion/ etc. hold byte-identical copies)."""
    if not path.startswith("kernel_wiki/"):
        return None
    m = re.search(r"aka-cuda-operators-20261030/operators/(.+?)/performance", path)
    if m:
        return "1030:" + m.group(1)
    m = re.search(r"aka-four-problems-20261019/validation-20261021/results/([^/]+?)(?:\.job\.json|\.submission\.json|\.submission\.log)?/", path + "/")
    if m and m.group(1) not in ("latest_collection.log",):
        return "1021:" + m.group(1)
    return None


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


def chao2(S, f, m):
    """Bias-corrected Chao2 for incidence data over m occasions (Chao 1987; EstimateS form).
    f[k] = number of boards seen on exactly k occasions."""
    q1, q2 = f.get(1, 0), f.get(2, 0)
    a = (m - 1) / m
    est = S + a * q1 * (q1 - 1) / (2 * (q2 + 1))
    var = (a * q1 * (q1 - 1) / (2 * (q2 + 1)) + a ** 2 * q1 * (2 * q1 - 1) ** 2 / (4 * (q2 + 1) ** 2)
           + a ** 2 * q1 ** 2 * q2 * (q1 - 1) ** 2 / (4 * (q2 + 1) ** 4))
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
    """Moment estimate (mean simulated S == observed S) and 95% test-inversion interval,
    with both the point and the interval ends interpolated between grid values."""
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
    pge = np.array([x[2] for x in stats])  # P(S_sim >= S_obs): rises with N
    ple = np.array([x[3] for x in stats])  # P(S_sim <= S_obs): falls with N

    def crossing(p, rising):
        idx = np.nonzero(p >= 0.025)[0]
        if not len(idx):
            return float("nan")
        i = idx[0] if rising else idx[-1]
        j = i - 1 if rising else i + 1
        if j < 0 or j >= len(p) or p[i] == p[j]:
            return float(Ns[i])
        return float(Ns[j] + (0.025 - p[j]) * (Ns[i] - Ns[j]) / (p[i] - p[j]))

    lo, hi = crossing(pge, True), crossing(ple, False)
    return {"point": point, "lo95": lo, "hi95": hi,
            "curve": [{"N": int(N), "mean_S": m} for N, _, _, _, m in stats]}


def chapman(n1, n2, m):
    N = (n1 + 1) * (n2 + 1) / (m + 1) - 1
    var = (n1 + 1) * (n2 + 1) * (n1 - m) * (n2 - m) / ((m + 1) ** 2 * (m + 2))
    # log-normal style interval on the unobserved part (Chao 1987, as for Chao2)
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
        "mainland_installed_floor": GPUS_PER_SERVER * sum(math.ceil(n / GPUS_PER_SERVER) for n in clusters.values()),
        "ulanqab_installed_floor": GPUS_PER_SERVER * sum(math.ceil(n / GPUS_PER_SERVER) for c, n in clusters.items() if "-wlcb-" in c),
        "ulanqab_attested": site.get("wlcb", 0),
    }

    # boards seen both with a host name and in a host-less record: which sites do they sit in?
    kinds_by = defaultdict(set)
    for o in obs:
        if o["uuid"]:
            kinds_by[o["uuid"]].add(o["kind"])
    link = [g for g in gpus if g["hosts"] and kinds_by[g["uuid"]] - {"env_host"}]
    out["floors"]["linking_boards"] = len(link)
    out["floors"]["linking_board_sites"] = dict(Counter(g["sites"] for g in link))

    # ---------------- capture-recapture ----------------
    import popmodel
    occ = occasions(obs)
    S, D, f = freq(occ)
    M = len(occ)
    names = list(occ)
    ks = [len(occ[b]) for b in names]
    ch = chao2(S, f, M)
    q_obs = (f.get(1, 0), f.get(2, 0), sum(v for k, v in f.items() if k >= 3))
    uni = popmodel.uniform_fit(ks, S)
    host_occ = occasions(obs, kinds={"env_host"})
    dev_occ = {b: s for b, s in occ.items() if b not in host_occ and b.startswith("1030:")}
    n1 = len(set().union(*host_occ.values()))
    n2 = len(set().union(*dev_occ.values()))
    mm = len(set().union(*host_occ.values()) & set().union(*dev_occ.values()))
    cp = chapman(n1, n2, mm)
    exp_sp = popmodel.spectrum(uni["mle"], ks)
    gof = popmodel.gof(uni["mle"], ks, q_obs, rng, reps=4000)
    group = {b: ("host-record benchmarks" if b in host_occ else
                 "10-21 validation runs" if b.startswith("1021:") else "host-less benchmarks") for b in names}
    ov = popmodel.overlap(occ, group, uni["mle"])
    groups_vec = ["host" if b in host_occ else "other" for b in names]
    rec = popmodel.recovery(ks, groups_vec, [150, 250, 400, 800], rng, reps=1000)
    het = popmodel.heterogeneity_scan(ks, S, q_obs, rng, reps=300)
    mix = popmodel.mixture_demo(ks, 250, 10000, 0.001, rng, reps=300)
    out["capture"] = {
        "occasions": M, "occasions_1030": sum(b.startswith("1030:") for b in occ),
        "occasions_1021": sum(b.startswith("1021:") for b in occ),
        "occasion_sizes": dict(sorted(Counter(ks).items())),
        "draws": D, "distinct": S, "repeat_draws": D - S,
        "freq": {str(k): v for k, v in sorted(f.items())},
        "chao2": {"point": ch[0], "lo95": ch[1], "hi95": ch[2]},
        "uniform_exact": {k: v for k, v in uni.items() if k != "profile"},
        "uniform_profile": uni["profile"],
        "expected_spectrum_at_mle": {"q1": exp_sp[1], "q2": exp_sp[2], "q3plus": float(exp_sp[3:].sum())},
        "gof": gof, "overlap": ov, "recovery": rec, "heterogeneity": het, "mixture_demo": mix,
        "chapman_illustration": {"n1_host_record_benchmarks": n1, "n2_hostless_1030_benchmarks": n2, "m": mm,
                                 "point": cp[0], "lo95": cp[1], "hi95": cp[2],
                                 "note": "n2 counts only the host-less 2026-10-30 benchmarks; the 5 boards seen "
                                         "with and without a host include 2 seen in the 10-21 nvidia-smi runs"},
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
    t_peak = max((a for a, _, _ in iv.values()), key=lambda t: sum(1 for a, b, _ in iv.values() if a <= t < b))
    burst = [k for k, (a, b, _) in iv.items() if a <= t_peak < b]
    out["concurrency"]["running_at_peak"] = len(burst)

    # dependence variants. A benchmark occasion holds 2-4 boards from separate arms; merging the
    # 16 simultaneous Nsight arms moves one board out of each of 16 benchmarks into a single new
    # occasion (the benchmarks keep their other arm), so the count of occasions goes UP by one.
    def regroup(take):
        o2 = {b: set(s_) for b, s_ in occ.items()}
        for name, pairs in take:
            o2[name] = set()
            for b, u in pairs:
                if b in o2 and u in o2[b]:
                    o2[b].discard(u)
                    o2[name].add(u)
        return {b: s_ for b, s_ in o2.items() if s_}

    v1021 = [(b, u) for b, s_ in occ.items() if b.startswith("1021:") for u in s_]
    variants = {
        "burst": (f"{len(burst)} simultaneous Nsight arms as one occasion", regroup([("burst", burst)])),
        "v1021": ("10-21 validation runs as one occasion", regroup([("v1021", v1021)])),
        "both": ("Both of the above", regroup([("burst", burst), ("v1021", v1021)])),
    }
    var_out = {}
    for key, (label, o2) in variants.items():
        S2, D2, f2 = freq(o2)
        c2 = chao2(S2, f2, len(o2))
        var_out[key] = {"label": label, "occasions": len(o2), "distinct": S2, "incidences": D2,
                        "freq": {str(k): v for k, v in sorted(f2.items())},
                        "point": c2[0], "lo95": c2[1], "hi95": c2[2]}
    out["capture"]["dependence_variants"] = var_out

    # summary. Reference model = exact closed uniform pool; Chao2 alongside. Lower side of the
    # range = the uniform model's 95% lower limit; the upper side is not identified by the data.
    out["central"] = {"reference": "exact uniform closed pool (MLE)", "uniform_mle": uni["mle"],
                      "uniform_lo95": uni["lo95"], "uniform_hi95": uni["hi95"],
                      "chao2": ch[0], "chao2_lo95": ch[1], "chao2_hi95": ch[2],
                      "range_low": uni["lo95"], "upper_identified": False}

    # ---------------- sensitivity ----------------
    rows = []

    def row(name, floor, est, note):
        rows.append({"assumption": name, "floor": floor, "central": est, "note": note})

    row("Reference: exact uniform closed pool, all 90 boards", S_all, uni["mle"],
        f"95%: {uni['lo95']}-{uni['hi95']}; {M} runs, {D} run-board pairs")
    row("Chao2 over the same runs", S_all, ch[0],
        f"95%: {ch[1]:.0f}-{ch[2]:.0f}; Q1={f.get(1, 0)}, Q2={f.get(2, 0)}, Q3={f.get(3, 0)}")
    row("Ulanqab-labelled clusters only", out["floors"]["ulanqab_attested"], None, "observed boards; no pool estimate by site")
    row("'sh' cluster only (location unverified)", site.get("sh", 0), None, "observed boards")
    row("No site in the records", site.get("unattributed", 0), None, "not assigned to any site")
    drop4 = {g["uuid"] for g in gpus if not g["names"] and not g["sm_counts"]}
    occ4 = occasions(obs, drop=drop4)
    S4, _, f4 = freq(occ4)
    u4 = popmodel.uniform_fit([len(x) for x in occ4.values()], S4)
    row(f"Drop the {len(drop4)} UUIDs known only from benchmark context", S4, u4["mle"],
        f"exact uniform 95%: {u4['lo95']}-{u4['hi95']}; Chao2 {chao2(S4, f4, len(occ4))[0]:.0f}")
    pipes = {}
    for label, sub in (("Host-record benchmarks + 10-21 runs only", {b: s_ for b, s_ in occ.items() if b in host_occ or b.startswith("1021:")}),
                       ("Host-less benchmarks only", dev_occ)):
        Sp, Dp, fp = freq(sub)
        kp = [len(x) for x in sub.values()]
        up = popmodel.uniform_fit(kp, Sp)
        cpc = chao2(Sp, fp, len(sub))
        pipes[label] = {"distinct": Sp, "occasions": len(sub), "uniform_mle": up["mle"], "uniform_lo95": up["lo95"],
                        "uniform_hi95": up["hi95"], "chao2": cpc[0]}
        row(label, Sp, up["mle"], f"exact uniform 95%: {up['lo95']}-{up['hi95']}; Chao2 {cpc[0]:.0f}; {len(sub)} occasions")
    both_sum = sum(v["uniform_mle"] for v in pipes.values())
    out["capture"]["pipelines"] = pipes
    out["capture"]["pipelines_sum"] = both_sum

    # joint diagnostics (composite-null bootstrap; N refitted on every simulated data set)
    glab = ["host-record" if b in host_occ else "10-21 runs" if b.startswith("1021:") else "host-less" for b in names]
    ids = {u: i for i, u in enumerate(sorted(set().union(*occ.values())))}
    sets_i = [{ids[u] for u in occ[b]} for b in names]
    joint = {"uniform": popmodel.joint_bootstrap(ks, glab, sets_i, rng, reps=4000)}
    for h in het:
        if h["cv"] > 0:
            cvh, Nh = h["cv"], h["N"]
            samp = (lambda r, cvh=cvh, Nh=Nh: popmodel.weighted_draws(r.gamma(1 / cvh ** 2, cvh ** 2, Nh), ks, r))
            joint[f"gamma_cv{cvh:g}"] = popmodel.joint_bootstrap(ks, glab, sets_i, rng, reps=2000, sampler=samp)
    ia = [i for i, g in enumerate(glab) if g != "host-less"]
    ib = [i for i, g in enumerate(glab) if g == "host-less"]
    SA = len(set().union(*[sets_i[i] for i in ia]))
    SB = len(set().union(*[sets_i[i] for i in ib]))
    SAB = len(set().union(*[sets_i[i] for i in ia]) & set().union(*[sets_i[i] for i in ib]))
    pf = popmodel.overlapping_pools([ks[i] for i in ia], SA, [ks[i] for i in ib], SB, SAB)
    pb = popmodel.pools_bootstrap(ks, glab, "host-less", pf, rng, reps=2000)
    sz = pb["sizes"]
    joint["three_pools"] = popmodel.joint_bootstrap(
        ks, glab, sets_i, rng, reps=2000,
        sampler=popmodel.pools_sampler(ks, glab, sz["A_only"], sz["B_only"], sz["shared"], "host-less"))
    out["capture"]["joint_diagnostics"] = joint
    out["capture"]["three_pools"] = {**pf, "S_A": SA, "S_B": SB, "S_AB": SAB, "bootstrap": pb}
    tp = out["capture"]["three_pools"]
    row("Two partly shared pools (pipeline A only / B only / both)", None, tp["N_union"],
        (f"bootstrap 95%: {tp['bootstrap']['lo95']:.0f}-{tp['bootstrap']['hi95']:.0f}; " if tp["bootstrap"]["hi95"] else
         f"bootstrap 95%: {tp['bootstrap']['lo95']:.0f} to no upper limit ({tp['bootstrap']['share_unbounded']:.0%} of simulations unbounded); ")
        + f"A {tp['N_A']:.0f}, B {tp['N_B']:.0f}, shared {tp['N_shared']:.0f}; "
        f"the only tested model the overlap pattern does not reject")
    for key in ("burst", "v1021", "both"):
        v = var_out[key]
        row(v["label"], None, v["point"],
            f"Chao2 95%: {v['lo95']:.0f}-{v['hi95']:.0f}; {v['occasions']} occasions, {v['incidences']} run-board pairs, "
            + ", ".join(f"Q{k}={n}" for k, n in v["freq"].items()))
    for h in het:
        if h["cv"] > 0:
            row(f"Uneven use across boards, CV {h['cv']:g}", None, h["N"],
                f"N whose simulated mean distinct count is {S}; PPS sampling without replacement")
    row(f"Mixture: 250 boards + 10,000 drawn 1,000x less often (true N = {mix['true_N']:,})", None, mix["median_chao2"],
        f"median Chao2 on simulated data; mean distinct {mix['mean_S']:.0f}")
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
        by, repos, posts = defaultdict(set), defaultdict(set), defaultdict(set)
        unlinked = set()
        for r in rows_gh:
            if r["codename"]:  # only boards reporting under a disguised name count
                by[r["class"]].add(r["uuid"])
                repos[r["class"]].add(r["repo"])
                posts[r["class"]].add(r["url"])
            elif r["class"]:
                unlinked.add(r["uuid"])
        ks_uuids = {g["uuid"] for g in gpus}
        out["github"] = {c: {"uuids": len(s), "repos": len(repos[c]), "posts": len(posts[c]),
                             "overlap_with_kernelschema": len(s & ks_uuids)} for c, s in sorted(by.items())}
        out["github_true_name_only"] = len(unlinked)

    json.dump(out, open(os.path.join(RES, "model.json"), "w"), indent=1, default=float)

    with open(os.path.join(RES, "sensitivity.md"), "w") as fh:
        fh.write("| Assumption changed | Boards observed | Pool estimate | Note |\n|---|---:|---:|---|\n")
        for r in rows:
            fl = "–" if r["floor"] is None else f"{r['floor']}"
            ce = "–" if r["central"] is None else f"{r['central']:,.0f}"
            fh.write(f"| {r['assumption']} | {fl} | {ce} | {r['note']} |\n")
    with open(os.path.join(RES, "recovery.md"), "w") as fh:
        fh.write("| Allocation mechanism (simulated, true N known) | True N | Chao2: median error | Chao2: 95% coverage "
                 "| Uniform MLE: median error | Uniform: 95% coverage |\n|---|---:|---:|---:|---:|---:|\n")
        for r in out["capture"]["recovery"]:
            if r["N"] in (250, 800):
                fh.write(f"| {r['scenario']} | {r['N']} | {r['chao2_median_rel_err']:+.0%} | {r['chao2_coverage']:.0%} "
                         f"| {r['uniform_median_rel_err']:+.0%} | {r['uniform_coverage']:.0%} |\n")

    fl = out["floors"]
    print(f"observed {fl['observed_uuids']} UUIDs; sites {fl['observed_by_site']}; buses {fl['pci_bus_counts']}")
    print(f"servers >= {fl['servers_floor']} {fl['servers_floor_parts']} -> installed floor {fl['installed_floor']}")
    c = out["capture"]
    print(f"capture: {c['occasions']} occasions, {c['draws']} incidences, {c['distinct']} distinct, freq {c['freq']}")
    print(f"  uniform exact {c['uniform_exact']}; chao2 {ch[0]:.0f} ({ch[1]:.0f}-{ch[2]:.0f}); gof p={c['gof']['p_value']:.3f} exp={c['expected_spectrum_at_mle']}")
    print(f"  overlap {c['overlap']}")
    for kk, v in c["dependence_variants"].items():
        print(f"  variant {kk}: {v['point']:.0f} ({v['lo95']:.0f}-{v['hi95']:.0f}) occ={v['occasions']} inc={v['incidences']} f={v['freq']}")
    for r in c["recovery"]:
        print(f"  recovery {r['scenario'][:38]:38s} N={r['N']:4d} chao2 {r['chao2_median_rel_err']:+.2f}/{r['chao2_coverage']:.2f} uni {r['uniform_median_rel_err']:+.2f}/{r['uniform_coverage']:.2f}")
    print(f"  heterogeneity {c['heterogeneity']}")
    print(f"  mixture {c['mixture_demo']}")
    print(f"central {out['central']}")
    print(f"concurrency {out['concurrency']}")
    if "github" in out:
        print("github:", out["github"])


if __name__ == "__main__":
    main()
