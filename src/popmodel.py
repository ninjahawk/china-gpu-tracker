"""Population models for the benchmark platform's GPU pool.

Reference model: a closed pool of N boards; capture occasion i draws k_i distinct boards
uniformly at random, independently of other occasions. Everything here is exact or
simulated with a fixed seed.

  exact_pmf(N, ks)        exact distribution of the number of distinct boards S
  uniform_fit(ks, S)      exact maximum likelihood N and 95% test-inversion interval
  spectrum(N, ks)         expected frequency spectrum E[Q_r] (Poisson-binomial)
  gof(...)                parametric-bootstrap goodness of fit of (Q1, Q2, Q3+)
  overlap(...)            observed vs expected pairwise overlaps, within/across pipelines
  recovery(...)           estimator bias and interval coverage when N is known
  weighted_draws(...)     unequal-propensity allocation, sequential PPS without replacement
"""
import math

import numpy as np


# ---------------------------------------------------------------- exact uniform model
def _log_comb(n, k):
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def exact_pmf(N, ks):
    """P(S = s) for s = 0..sum(ks): after each occasion the number of new boards J given d
    already seen is hypergeometric(N, N - d, k)."""
    top = sum(ks)
    p = np.zeros(top + 1)
    p[0] = 1.0
    lc_N = {k: _log_comb(N, k) for k in set(ks)}
    for k in ks:
        nxt = np.zeros_like(p)
        for d in np.nonzero(p > 1e-300)[0]:
            for j in range(max(0, k - d), min(k, N - d) + 1):
                lp = _log_comb(N - d, j) + _log_comb(d, k - j) - lc_N[k]
                nxt[d + j] += p[d] * math.exp(lp)
        p = nxt
    return p


def expected_distinct(N, ks):
    return N * (1 - np.prod([1 - k / N for k in ks]))


def uniform_fit(ks, S, n_max=6000):
    """Exact MLE of N and the set of N not rejected by a two-sided 5% test on S."""
    rows = []
    N = max(S, max(ks))
    step = 1
    while N <= n_max:
        p = exact_pmf(N, ks)
        rows.append((N, p[S], p[: S + 1].sum(), p[S:].sum()))
        N += step
        if N > 1000:
            step = 5
    Ns = np.array([r[0] for r in rows])
    lik = np.array([r[1] for r in rows])
    ok = [(N, lo, hi) for N, _, lo, hi in rows if lo >= 0.025 and hi >= 0.025]
    mle = int(Ns[np.argmax(lik)])
    # moment estimate: E[S | N] = S
    lo_n, hi_n = S, n_max
    for _ in range(80):
        mid = (lo_n + hi_n) / 2
        if expected_distinct(mid, ks) < S:
            lo_n = mid
        else:
            hi_n = mid
    return {"mle": mle, "moment": (lo_n + hi_n) / 2,
            "lo95": int(min(r[0] for r in ok)), "hi95": int(max(r[0] for r in ok)),
            "profile": [{"N": int(n), "lik": float(l)} for n, l in zip(Ns, lik) if n <= 1500]}


def spectrum(N, ks):
    """Expected number of boards seen on exactly r occasions, r = 0..m."""
    p = np.array([1.0])
    for k in ks:
        q = k / N
        p = np.convolve(p, [1 - q, q])
    return N * p


# ---------------------------------------------------------------- simulation helpers
def uniform_draws(N, ks, rng):
    """Incidence list: for each occasion, an array of k distinct board ids."""
    return [rng.choice(N, k, replace=False) for k in ks]


def weighted_draws(w, ks, rng):
    """Sequential probability-proportional-to-weight sampling without replacement
    (exponential-key method)."""
    out = []
    for k in ks:
        keys = rng.exponential(size=len(w)) / w
        out.append(np.argpartition(keys, k - 1)[:k])
    return out


def stats_of(draws):
    ids, cnt = np.unique(np.concatenate(draws), return_counts=True)
    S = len(ids)
    q = np.bincount(cnt, minlength=4)
    return S, int(q[1]), int(q[2]), int(q[3:].sum())


def chao2(S, q1, q2, m):
    a = (m - 1) / m
    est = S + a * q1 * (q1 - 1) / (2 * (q2 + 1))
    var = (a * q1 * (q1 - 1) / (2 * (q2 + 1)) + a ** 2 * q1 * (2 * q1 - 1) ** 2 / (4 * (q2 + 1) ** 2)
           + a ** 2 * q1 ** 2 * q2 * (q1 - 1) ** 2 / (4 * (q2 + 1) ** 4))
    T = est - S
    if T <= 0:
        return est, S, S
    C = math.exp(1.96 * math.sqrt(math.log(1 + var / T ** 2)))
    return est, S + T / C, S + T * C


def gof(N, ks, obs, rng, reps=4000):
    """Parametric bootstrap under the fitted uniform model. Statistic: Pearson distance of
    (Q1, Q2, Q3+) from its expectation. Returns expectations and p-value."""
    sims = np.array([stats_of(uniform_draws(N, ks, rng))[1:] for _ in range(reps)], dtype=float)
    mu = sims.mean(axis=0)
    sd2 = np.maximum(sims.var(axis=0), 1e-9)
    d_obs = (((np.array(obs, float) - mu) ** 2) / sd2).sum()
    d_sim = (((sims - mu) ** 2) / sd2).sum(axis=1)
    return {"expected_q1_q2_q3plus": mu.tolist(), "observed": list(obs),
            "p_value": float((d_sim >= d_obs).mean())}


def overlap(occ_sets, groups, N):
    """Observed vs expected (k_i k_j / N) pairwise overlaps, summed within and across groups.
    groups: occasion name -> group label."""
    names = list(occ_sets)
    res = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            key = "within " + groups[a] if groups[a] == groups[b] else "across " + "/".join(sorted((groups[a], groups[b])))
            r = res.setdefault(key, {"pairs": 0, "observed": 0, "expected": 0.0})
            r["pairs"] += 1
            r["observed"] += len(occ_sets[a] & occ_sets[b])
            r["expected"] += len(occ_sets[a]) * len(occ_sets[b]) / N
    return res


# ---------------------------------------------------------------- estimator recovery
def _uniform_tables(ks, n_grid):
    """Precomputed exact pmfs so the uniform MLE / interval for any S is a lookup."""
    P = np.array([exact_pmf(N, ks) for N in n_grid])
    return P


def recovery(ks, groups_vec, true_Ns, rng, reps=1000, n_grid=None):
    """Bias / coverage of Chao2 and the exact-uniform estimator under allocation mechanisms.
    groups_vec: list of group labels per occasion (for the disjoint-subpool scenario)."""
    if n_grid is None:
        n_grid = np.unique(np.concatenate([np.arange(60, 1000, 2), np.arange(1000, 6001, 25)]))
    P = _uniform_tables(ks, n_grid)
    cum = np.cumsum(P, axis=1)
    m = len(ks)
    g_idx = np.array([0 if g == groups_vec[0] else 1 for g in groups_vec])

    def uni_est(S):
        lik = P[:, S]
        lo_tail = cum[:, S]
        hi_tail = 1 - (cum[:, S - 1] if S > 0 else 0)
        ok = n_grid[(lo_tail >= 0.025) & (hi_tail >= 0.025)]
        return n_grid[np.argmax(lik)], (ok.min() if len(ok) else np.nan), (ok.max() if len(ok) else np.nan)

    def scenario(name, N):
        if name == "uniform":
            return uniform_draws(N, ks, rng)
        if name == "uneven use (gamma CV 1)":
            return weighted_draws(rng.gamma(1.0, 1.0, N), ks, rng)
        if name == "sticky reuse (30% of draws repeat a recent board)":
            out, recent = [], []
            for k in ks:
                d = set()
                while len(d) < k:
                    if recent and rng.random() < 0.3:
                        d.add(int(rng.choice(recent)))
                    else:
                        d.add(int(rng.integers(N)))
                d = np.array(sorted(d))
                out.append(d)
                recent = (recent + d.tolist())[-12:]
            return out
        if name == "anti-reuse (avoids last 20 boards used)":
            out, recent = [], []
            for k in ks:
                allowed = np.setdiff1d(np.arange(N), recent) if len(recent) < N - k else np.arange(N)
                d = rng.choice(allowed, k, replace=False)
                out.append(d)
                recent = (list(recent) + d.tolist())[-20:]
            return out
        if name == "two pipelines on 70%-disjoint sub-pools":
            shared = int(0.3 * N)
            half = (N - shared) // 2
            poolA = np.arange(0, shared + half)
            poolB = np.concatenate([np.arange(0, shared), np.arange(shared + half, N)])
            return [rng.choice(poolA if g == 0 else poolB, k, replace=False) for k, g in zip(ks, g_idx)]
        raise ValueError(name)

    names = ["uniform", "uneven use (gamma CV 1)", "sticky reuse (30% of draws repeat a recent board)",
             "anti-reuse (avoids last 20 boards used)", "two pipelines on 70%-disjoint sub-pools"]
    out = []
    for name in names:
        for N in true_Ns:
            c_est, c_cov, u_est, u_cov = [], 0, [], 0
            for _ in range(reps):
                S, q1, q2, _ = stats_of(scenario(name, N))
                e, lo, hi = chao2(S, q1, q2, m)
                c_est.append(e)
                c_cov += lo <= N <= hi
                ue, ulo, uhi = uni_est(S)
                u_est.append(ue)
                u_cov += ulo <= N <= uhi
            c_est, u_est = np.array(c_est), np.array(u_est)
            out.append({"scenario": name, "N": N,
                        "chao2_median_rel_err": float(np.median(c_est) / N - 1),
                        "chao2_coverage": c_cov / reps,
                        "uniform_median_rel_err": float(np.median(u_est) / N - 1),
                        "uniform_coverage": u_cov / reps})
    return out


def heterogeneity_scan(ks, S_obs, q_obs, rng, cvs=(0.0, 0.5, 1.0, 1.5, 2.0), reps=300):
    """For each CV, the N whose simulated mean S equals the observed S, plus how often the
    simulated (Q2 + Q3+) lands within +-3 of the observed value at that N (data fit)."""
    res = []
    for cv in cvs:
        lo, hi = S_obs, 20000
        for _ in range(12):  # bisection on log scale using a modest number of reps
            mid = int(math.sqrt(lo * hi))
            Ss = []
            for _ in range(30):
                w = rng.gamma(1 / cv ** 2, cv ** 2, mid) if cv > 0 else np.ones(mid)
                Ss.append(stats_of(weighted_draws(w, ks, rng))[0])
            if np.mean(Ss) < S_obs:
                lo = mid
            else:
                hi = mid
            if hi / lo < 1.05:
                break
        N = int(math.sqrt(lo * hi))
        sims = []
        for _ in range(reps):
            w = rng.gamma(1 / cv ** 2, cv ** 2, N) if cv > 0 else np.ones(N)
            sims.append(stats_of(weighted_draws(w, ks, rng)))
        sims = np.array(sims)
        repeats = sims[:, 2] + sims[:, 3]
        res.append({"cv": cv, "N": N, "mean_S": float(sims[:, 0].mean()),
                    "share_fit": float(np.mean(np.abs(repeats - (q_obs[1] + q_obs[2])) <= 3))})
    return res


def mixture_demo(ks, N_core, extra, p_ratio, rng, reps=500):
    """A pool of N_core easily drawn boards plus `extra` boards that are drawn p_ratio times
    as often. Returns the distribution of S and Chao2: the data barely move."""
    w = np.concatenate([np.ones(N_core), np.full(extra, p_ratio)])
    sims = [stats_of(weighted_draws(w, ks, rng)) for _ in range(reps)]
    S = np.array([s[0] for s in sims])
    c = np.array([chao2(s[0], s[1], s[2], len(ks))[0] for s in sims])
    return {"N_core": N_core, "extra": extra, "relative_rate": p_ratio, "true_N": N_core + extra,
            "mean_S": float(S.mean()), "median_chao2": float(np.median(c))}
