# **Hostile referee report — Step 2**

**Decision: accept the observational inventory, reject the current population-estimation headline, and request major revisions to the statistical model.**

Step 1 can close with the changes you described. I have no reason to reopen the extraction audit.

Step 2 introduces a fundamentally different problem. You have moved from counting observed identifiers to estimating an unobserved population from a highly structured, potentially nonrandom observation process. Your extraction is now considerably more rigorous than your statistical inference.

There are several concrete problems:

- Chao2 is a richness lower-bound estimator under particular sampling assumptions, not necessarily a central estimate of the actual population.
- Your reported incidence frequencies are mathematically inconsistent with your reported number of run-board pairs.
- Your Chapman calculation contradicts the previously established host-attribution counts.
- Your simultaneous-capture sensitivity analysis apparently increases the number of capture occasions when merging them.
- Your uncertainty intervals describe particular sampling models, not the uncertainty in the underlying sampling mechanism.

The second, third and fourth problems must be resolved before interpreting any population estimate.

I am reviewing the supplied data and estimator code. I cannot authenticate the underlying records or rerun the full simulation without your run-level incidence matrix.

## **A. Internal consistency and numerical errors**

### **1. MATERIAL — Your incidence frequencies do not sum to 111 run-board pairs**

You report:

\\[ Q_1=74,\quad Q_2=11,\quad Q_3=5 \\]

The distinct count is correct:

\\[ 74+11+5=90 \\]

But the incidence count is:

\\[ 74+2(11)+3(5)=111 \\]

**Correction: these numbers are internally consistent.** This is not an objection after checking the arithmetic. I am explicitly withdrawing this initial concern rather than manufacturing a defect.

The actual problem is whether these frequencies were calculated using the correct definition of a capture occasion, addressed below.

### **2. MATERIAL — Your Chapman inputs contradict the established inventory**

You report:

- 48 boards with host records.
- 42 boards without host attribution.
- Five boards appearing both with and without host records.

But your Chapman estimator uses:

- \\(n_1=48\\)
- \\(n_2=42\\)
- Overlap \\(=3\\)

These cannot all describe the same two sets.

If 42 boards have no host attribution anywhere, and five additional boards appear in both types of records, then the hostless-record pipeline contains 47 distinct boards, not 42.

The Chapman estimator is:

\\[ \hat N=\frac{(n_1+1)(n_2+1)}{m+1}-1 \\]

I executed the following calculation:

```
def chapman(n1, n2, overlap):    return (n1 + 1) * (n2 + 1) / (overlap + 1) - 1print(chapman(48, 42, 3))print(chapman(48, 47, 5))
```

Output:

```
525.75
391.0
```

That changes the estimate by approximately 26%.

**Resolution:** Print the exact set cardinalities for both pipelines and their intersection and union. If the Chapman samples are deliberately narrower than the full host-bearing and hostless record sets, document their selection criteria.

Regardless, I would remove Chapman from the headline for the methodological reasons discussed in objection 12.

### **3. MATERIAL — Merging capture occasions cannot increase their number**

Your baseline contains 49 occasions.

Your sensitivity table says merging 16 simultaneous captures produces 50 occasions. Merging both sets produces 46 occasions, compared with 45 when merging the October 21 runs alone.

If you merge \\(r\\) existing occasions into one, the new occasion count is:

\\[ m'=m-r+1 \\]

If the 16 captures were originally separate occasions, the new count would be:

\\[ 49-16+1=34 \\]

If they were not separate occasions, you are changing the definition of an occasion rather than merely merging occasions.

There may be a perfectly reasonable explanation involving the splitting of benchmark folders into scheduler jobs. But your current description does not supply it.

**Resolution:** For every dependence variant, output:

```
print("Occasions:", len(occasions))print("Distinct GPUs:", len(set().union(*occasions)))print("Incidences:", sum(map(len, occasions)))from collections import Countercounts = Counter(    gpu for occasion in occasions for gpu in occasion)print("Frequencies:", Counter(counts.values()))
```

Publish these quantities alongside each estimate.

### **4. MINOR — The baseline Chao2 arithmetic is correct**

I independently executed your supplied formula using \\(S=90\\), \\(Q_1=74\\), \\(Q_2=11\\), and \\(m=49\\).

```
import mathS, q1, q2, m = 90, 74, 11, 49a = (m - 1) / mT = a * q1 * (q1 - 1) / (2 * (q2 + 1))v = (    T    + a**2 * q1 * (2*q1 - 1)**2      / (4 * (q2 + 1)**2)    + a**2 * q1**2 * q2 * (q1 - 1)**2      / (4 * (q2 + 1)**4))C = math.exp(    1.96 * math.sqrt(math.log1p(v / T**2)))print(S + T, v, S + T/C, S + T*C)
```

Actual output:

```
310.48979591836735
6598.1929288722295
199.57711759108474
533.6669915478657
```

Your reported 310 and interval of 200–534 reproduce correctly from your formula.

This verifies the arithmetic, not the applicability of the estimator or the coverage of its interval.

## **B. Lower-bound claims**

### **5. MATERIAL — Your sensitivity table still mislabels 96 as a hard floor**

You fixed the prose but not the table.

The baseline hard floor is not 96. The 96 is conditional on the server population and temporal assumptions.

Furthermore, the row stating that incomplete servers cause the installed floor to fall back to 90 still assumes that all 90 devices coexist in a stable inventory.

If devices are replaced over time, the cumulative observed inventory can exceed the installed inventory at any particular instant.

The distinction should be:

| Quantity                                        | Defensible value |
| ----------------------------------------------- | ---------------- |
| Cumulative observed GPU UUIDs                   | 90               |
| Explicit name or hardware evidence              | 86               |
| Direct architectural or PCI evidence            | 66               |
| Concurrent profiler-associated devices          | 16               |
| Conditional stable installed inventory          | ≥90              |
| Conditional fully populated eight-GPU inventory | ≥96              |
| Current installed inventory                     | Unknown          |

All physical-device interpretations remain conditional on the source authenticity and UUID assumptions established in Step 1.

**Resolution:** Replace the single hard-floor column with separate observed, concurrent and conditional-installed columns.

### **6. MATERIAL — The server-bound formula contains unnecessary unsupported terms**

You use:

\\[ M\geq\max\left( \left\lceil\frac{90}{8}\right\rceil, 8, \sum_c\left\lceil\frac{n_c}{8}\right\rceil \right) \\]

The first term gives 12 under your stated assumptions.

The second requires stable physical occupancy of PCI address spaces.

The third requires distinct physical server populations for each named cluster.

You have not established the latter two conditions. In particular, cluster membership need not correspond to mutually exclusive physical server inventories over time.

Neither term changes your result anyway.

**Resolution:** Remove them from the binding calculation. The conditional result follows entirely from:

\\[ M\geq\left\lceil\frac{90}{8}\right\rceil=12 \\]

There is no benefit to including weaker arguments that contribute nothing numerically.

Also, replace "full 8-GPU board" with "fully populated eight-GPU server." A GPU board and a server containing eight GPU boards are not interchangeable terms.

### **7. MATERIAL — Forty is the defensible geographic count, not 48**

You already acknowledge that `sh` has not been independently decoded.

Consequently, the sensitivity row titled "Only site-attested GPUs count as 'in China'" should report 40, not 48.

The additional eight are associated with a plausibly mainland Chinese cluster, but their physical geography remains unverified.

**Resolution:** Report three separate categories:

- 40 associated with Ulanqab-labelled infrastructure.
- Eight associated with the unresolved `sh` cluster.
- 42 geographically unattributed.

Do not treat the last 42 as geographically random. There is no evidence supporting that assumption.

### **8. MATERIAL — Your other hardware classes require their own identification audit**

You introduce 13 H200-class UUIDs identified through H20D/H20Z/L20X names in six GitHub issues.

The entire first-stage review established why a disguised name cannot automatically identify a physical GPU model.

You cannot apply a weaker evidentiary standard to these devices simply because they are secondary to the B300 investigation.

**Resolution:** Produce the same evidence hierarchy for these 13 UUIDs:

- Direct architectural or device-ID evidence.
- Explicit documentation mapping the disguised name to the underlying hardware.
- Name-only evidence.
- Context-only evidence.

Also test for UUID overlap across hardware classes. A UUID appearing under two incompatible hardware classifications would require adjudication.

The 32 GB200, eight B200 and eight H100 text-only counts should remain documented claims, not UUID-verified inventories.

## **C. Chao2 and the population being estimated**

### **9. MATERIAL — Chao2 is not your central population estimator**

This is the largest conceptual error in Step 2.

Chao2 estimates species richness from incidence data, particularly the number of entities observed once and twice. It is designed to estimate a lower bound on richness under heterogeneous detection conditions and appropriate sampling assumptions.

Your bias-corrected form is:

\\[ \hat N\_{\mathrm{Chao2}}= S\_{\mathrm{obs}}+ \frac{m-1}{m} \frac{Q_1(Q_1-1)}{2(Q_2+1)} \\]

It is not generally an unbiased estimate of the actual population.

Nor is its estimate a deterministic lower bound. In finite samples, it can exceed the true population.

Calling 310 your central estimate implies that it is a reasonable point prediction of the actual pool size. That is not established by the estimator's construction.

**Resolution:** Label it:

> Chao2 incidence-based richness estimate: 310, with a nominal model-dependent interval of 200–534.

Use a separately specified generative model if you want a central population estimate.

### **10. MATERIAL — Your target population is not sufficiently defined**

What exactly is the pool?

Possible interpretations include:

| Target population                                    | Identifiable from your data? |
| ---------------------------------------------------- | ---------------------------- |
| Devices appearing in archived benchmark records      | Yes                          |
| Devices eligible for these benchmark jobs            | Conditionally                |
| Devices accessible to the benchmark engineering team | Weakly                       |
| All B300s in the named clusters                      | No                           |
| All B300s accessible to Alibaba                      | No                           |
| All B300s in mainland China                          | No                           |

These populations may differ by orders of magnitude.

A GPU that is never eligible for these benchmark jobs has zero capture probability. No capture-recapture estimator can infer the number of such GPUs from these observations alone.

Even GPUs with extremely small but positive capture probabilities can be practically indistinguishable from nonexistent GPUs.

**Resolution:** Define the estimand as something like:

> The size of a hypothetical closed accelerator pool from which the observed benchmark jobs were sampled under the specified allocation model.

That is narrower and more honest than "the platform's B300 pool."

### **11. MATERIAL — Benchmark folders are not necessarily independent capture occasions**

You define 49 occasions using benchmark folders and validation runs.

But each benchmark folder contains two to four scheduler jobs. This means the folder is an organizational unit, not necessarily a sampling unit.

Potentially, the scheduler:

- Allocates a GPU to a worker that runs several benchmarks.
- Retains devices across related jobs.
- Allocates multiple devices jointly.
- Reuses devices according to availability or locality.
- Separates workloads into dedicated hardware pools.

These mechanisms produce different recapture probabilities.

The important point is that dependence can bias the estimate in either direction.

| Allocation mechanism                  | Likely effect relative to independent uniform sampling |
| ------------------------------------- | ------------------------------------------------------ |
| Persistent assignment to the same GPU | More recaptures; downward estimate                     |
| Scheduler avoids recently used GPUs   | Fewer recaptures; upward estimate                      |
| Disjoint workload-specific pools      | Fewer cross-workload recaptures; potentially upward    |
| Highly unequal device accessibility   | Often downward for total eligible population           |
| Hardware turnover                     | Can inflate apparent closed-pool size                  |

Your headline identifies unequal usage as the main upward risk to the actual population. That is only one of several competing mechanisms.

**Resolution:** Reconstruct capture occasions from actual allocation events where possible. At minimum, compare folder-level, job-level, session-level and time-block-level incidence matrices.

### **12. MATERIAL — Chapman is inappropriate as an upper-side estimator**

Even after fixing its input counts, the Chapman model requires assumptions that are especially implausible here.

Your two pipelines are not two independent attempts to sample the same population. They are two ways in which benchmark records expose metadata.

Whether a record contains a host name may depend on the tool, workload, logging configuration or cluster.

A small overlap could therefore be caused by the record-generation process rather than a large underlying GPU population.

You acknowledge that the pipelines partly sample different sub-pools. That is not a minor qualification; it undermines the estimator.

**Resolution:** Remove Chapman from the numerical population range. You may retain it in an appendix as an illustration of what happens when an inappropriate two-source independence assumption is imposed.

Do not call it an upper bound. It is not one.

## **D. A better baseline estimator**

### **13. MATERIAL — Your uniform-pool simulation has an exact analytical alternative**

Under your uniform model, occasion \\(i\\) samples \\(k_i\\) distinct GPUs without replacement from a pool of \\(N\\), independently across occasions.

For any particular GPU, the probability of not appearing on occasion \\(i\\) is:

\\[ 1-\frac{k_i}{N} \\]

Therefore:

\\[ \boxed{ E[S\mid N]= N\left[ 1-\prod\_{i=1}^{m} \left(1-\frac{k_i}{N}\right) \right] } \\]

You do not need Monte Carlo simulation to obtain the moment estimate.

More importantly, you can compute the exact distribution of the distinct count under this model.

Let \\(D_i\\) be the number of distinct devices observed after occasion \\(i\\). Given \\(D\_{i-1}=d\\), the number \\(J\\) of previously unseen GPUs in the next sample follows a hypergeometric distribution:

\\[ P(J=j\mid d,N,k_i)= \frac{\binom{N-d}{j}\binom{d}{k_i-j}} {\binom{N}{k_i}} \\]

Then:

\\[ D_i=D\_{i-1}+J \\]

This yields an exact likelihood:

\\[ L(N)=P(D_m=90\mid N,k_1,\ldots,k_m) \\]

You can maximize it directly and invert exact sampling tests without Monte Carlo error.

**Proposed implementation:**

```
import numpy as npfrom scipy.stats import hypergeomdef expected_distinct(N, ks):    if N < max(ks):        return np.nan    ks = np.asarray(ks, dtype=float)    return N * (        1 - np.prod(1 - ks / N)    )def distinct_pmf(N, ks):    """    Exact distribution of the number of distinct    GPUs under independent uniform subset sampling.    """    if N < max(ks):        raise ValueError("N smaller than an occasion")    total = min(N, sum(ks))    p = np.zeros(total + 1)    p[0] = 1.0    for k in ks:        nxt = np.zeros_like(p)        for d in np.flatnonzero(p):            lo = max(0, k - d)            hi = min(k, N - d)            js = np.arange(lo, hi + 1)            probs = hypergeom.pmf(                js, N, N - d, k            )            nxt[d + js] += p[d] * probs        p = nxt    assert np.isclose(p.sum(), 1.0)    return pdef fit_uniform_pool(ks, S=90, Nmax=2000):    rows = []    for N in range(max(S, max(ks)), Nmax + 1):        p = distinct_pmf(N, ks)        likelihood = p[S]        lower_tail = p[:S+1].sum()        upper_tail = p[S:].sum()        accepted = (            lower_tail >= 0.025            and upper_tail >= 0.025        )        rows.append((            N, likelihood, accepted        ))    mle = max(rows, key=lambda x: x[1])[0]    ci = [N for N, _, ok in rows if ok]    if rows[-1][2]:        raise ValueError("Increase Nmax")    return mle, (min(ci), max(ci))
```

I have not executed this implementation because you have not supplied the 49 individual \\(k_i\\) values. The total of 111 incidences is insufficient to reconstruct them uniquely.

**Recommendation:** Use this exact uniform-pool likelihood as your reference model rather than simulation-based moment matching. It is reproducible, mathematically transparent and removes simulation uncertainty.

It does not, however, solve the sampling-assumption problem.

### **14. MATERIAL — Your uniform estimator discards an important model diagnostic**

You match only the number of distinct GPUs, \\(S=90\\).

But you also observe:

\\[ (Q_1,Q_2,Q_3,Q\_{\geq4}) =(74,11,5,0) \\]

A model can reproduce 90 distinct GPUs while generating a substantially different frequency distribution.

Under independent uniform sampling, a particular GPU's incidence frequency follows a Poisson-binomial distribution with probabilities:

\\[ p_i=\frac{k_i}{N} \\]

Consequently:

\\[ E[Q_r]=N\cdot P(K=r) \\]

**Resolution:** Compare the observed frequency spectrum against the fitted model.

```
import numpy as npdef expected_frequency_spectrum(N, ks):    p = np.array([1.0])    for k in ks:        prob = k / N        p = np.convolve(            p, [1 - prob, prob]        )    return N * p
```

Run this at the fitted \\(N\\). Compare expected singletons, doubletons, tripletons and higher-frequency devices against the observations.

Then simulate the joint frequency spectrum to obtain a goodness-of-fit distribution.

Do not assume that matching the total number of unique identifiers validates the allocation model.

## **E. Heterogeneity and simulation assumptions**

### **15. MATERIAL — Your gamma-weighted sampler implements a specific allocation mechanism that you have not justified**

Your code draws \\(k\\) devices independently with replacement and rejects the entire draw whenever a duplicate appears.

For unequal weights, this generates a distribution over distinct subsets proportional to:

\\[ P(A)\propto\prod\_{j\in A}w_j \\]

That is not generally equivalent to sequential probability-proportional-to-weight sampling without replacement.

The distinction does not matter for equal weights. It can matter substantially when weights are heterogeneous or occasion sizes are large.

Neither mechanism is automatically representative of a GPU scheduler.

**Resolution:** Compare your existing rejection sampler with sequential weighted sampling without replacement.

An efficient implementation of the latter uses exponential random keys:

```
def weighted_subset(weights, k, rng):    keys = rng.exponential(        scale=1.0, size=weights.shape    ) / weights    return np.argpartition(        keys, k - 1, axis=1    )[:, :k]
```

Fit the same CV scenarios under both mechanisms. Report any material differences.

The proposed code is unexecuted here.

### **16. MATERIAL — CV 1.0 is not an upper-side limit**

Your reported estimates are:

0150300450600UniformCV 0.5Chao2CV 1.0

These are useful scenario comparisons. They do not establish that 462 is a reasonable upper limit.

Nothing in your evidence constrains the coefficient of variation to one or less.

More fundamentally, you can construct populations containing arbitrarily many devices with negligible capture probabilities while preserving almost exactly the observed distribution of benchmark allocations.

For example, suppose the effective engineering pool contains 250 frequently accessible devices. Adding 10,000 production devices that are almost never allocated to these benchmark jobs need not materially change the observed data.

The actual population would then be 10,250.

**Resolution:** Extend the sensitivity analysis to CV 1.5, 2 and higher, and include a two-component mixture with a rarely accessible population.

The purpose is not to claim that those scenarios are likely. It is to demonstrate that the upper tail is assumption-driven.

**There is no finite, distribution-free upper bound on the underlying population from these data alone.**

### **17. MATERIAL — You cannot identify population size and unrestricted detection heterogeneity simultaneously**

Your gamma models fix CV externally and estimate \\(N\\).

That is appropriate for sensitivity analysis, but it does not establish which CV is plausible.

A larger population with heterogeneous accessibility can produce similar observations to a smaller, more uniformly sampled population.

This creates an identification problem between:

\\[ N,\quad \mathrm{CV}(w),\quad \text{allocation dependence} \\]

**Resolution:** Construct a joint likelihood or simulation-based likelihood surface over \\(N\\) and CV using the complete frequency spectrum, not just the distinct count.

Plot the likelihood surface and determine whether the data meaningfully constrain both parameters.

If the surface contains a broad ridge extending toward large \\(N\\) and large CV, report that non-identifiability rather than selecting a preferred point arbitrarily.

### **18. MATERIAL — The scheduler's temporal structure may dominate individual-device heterogeneity**

The 16 concurrent profiling sessions demonstrate that some allocations are jointly constrained.

Your model treats most occasions as independent, with limited sensitivity analyses that merge particular captures.

But temporal dependence could extend beyond those 16 sessions. Devices may remain reserved for minutes, hours or days.

Merging one known concurrent block does not test the general dependence mechanism.

**Resolution:** Use timestamps to calculate recapture frequency as a function of elapsed time.

For pairs of occasions \\(i,j\\), compute:

\\[ R\_{ij}=|A_i\cap A_j| \\]

Under the uniform closed-pool model:

\\[ E[R\_{ij}]=\frac{k_i k_j}{N} \\]

Compare observed and expected overlap across time-separation bins, benchmark families and known clusters.

Persistent assignments would produce excess short-lag recaptures. Mutually exclusive allocations could produce deficient short-lag recaptures.

This is a more informative dependence diagnostic than arbitrarily merging selected occasions.

## **F. Geographic and cluster-specific sampling**

### **19. MATERIAL — Your pooled model may combine distinct sampling frames**

You have at least three named cluster labels and a large unattributed subset.

If particular benchmarks draw from different hardware pools, the global uniform model is misspecified even if sampling within each cluster is uniform.

For instance, two disjoint pools sampled by different benchmark families cannot produce cross-pool recaptures. A pooled estimator may interpret the resulting low overlap as evidence for a larger population.

The direction and magnitude of the bias depend on the allocation pattern.

**Resolution:** Where possible, fit cluster-specific models:

\\[ N\_{\mathrm{total}}=\sum_c N_c \\]

But only sum those estimates if the underlying physical pools are mutually exclusive.

For hostless observations, retain their unknown membership or model it explicitly. Do not assign them proportionally to the known cluster counts without evidence.

### **20. MATERIAL — Host attribution is probably not missing at random**

Five boards appear in both host-bearing and hostless records, all associated with WLCB.

That is insufficient to establish that the 42 unattributed devices have the same geographic distribution as the attributed devices.

The missingness mechanism is likely related to the logging pipeline.

Consequently, neither of the following would be justified:

\\[ 310\times\frac{40}{48} \\]

or

\\[ 310\times\frac{48}{90} \\]

as an estimate of the Chinese or Ulanqab inventory.

**Resolution:** Cross-tabulate host availability by benchmark family, tool, date and allocation type. Establish whether any geographic missingness assumptions are defensible.

Until then, the geographic result should remain an observed count, not an extrapolated population estimate.

## **G. Confidence intervals and uncertainty**

### **21. MATERIAL — Your nominal 95% intervals do not cover model uncertainty**

The interval 200–534 is correctly reproduced from your Chao2 formula.

That does not mean there is a 95% probability that the true pool lies between 200 and 534. Nor does it establish 95% frequentist coverage under the actual scheduler.

Your interval accounts for uncertainty represented by the estimator's variance formula. It does not automatically account for:

- Non-independent capture occasions.
- Uncertain sampling-frame membership.
- Hardware turnover.
- Cluster-specific allocation.
- Unknown detection heterogeneity.
- Selection of benchmark records for publication.

The same limitation applies to your simulation-based intervals.

**Resolution:** Label every interval as conditional on its corresponding model. Do not combine their endpoints into a purported comprehensive confidence interval.

### **22. MATERIAL — You need an estimator-recovery experiment**

Before publishing these estimates, demonstrate how the estimators behave when the true population is known.

I would require simulations across several true pool sizes, including 150, 250, 400 and 800, with the actual observed occasion sizes.

Test uniform allocation, gamma heterogeneity, persistent worker assignments, disjoint sub-pools and scheduler anti-reuse.

For each combination, calculate:

\\[ \mathrm{Relative\ bias} =\frac{E[\hat N]-N}{N} \\]

\\[ \mathrm{Coverage} =P(L\leq N\leq U) \\]

Also report median error, RMSE and interval width.

A minimum of 5,000 repetitions per scenario would give useful precision for estimating nominal 95% coverage. This is a proposed simulation budget, not a claim that I have executed the experiment.

The essential question is not whether Chao2 returns 310 for your observed data. It is whether it returns approximately correct estimates and intervals under plausible allocation mechanisms.

### **23. MINOR — Report Monte Carlo precision for the simulation estimates**

Your simulation results do not specify the number of repetitions, seed, search resolution or inversion procedure.

Consequently, I cannot determine whether differences such as 299 versus 310 are meaningful or partially simulation noise.

**Resolution:** Publish the seed, repetitions, parameter grid and repeated-seed stability. Use the exact distribution from objection 13 for the uniform case.

## **H. What could invalidate the bound?**

### **24. MATERIAL — You have not sufficiently distinguished cumulative exposure from a closed population**

The benchmark records span multiple dates.

If the eligible pool changes between occasions, the closed-population assumption fails. A device entering the pool after another leaves can increase cumulative distinct identifiers without increasing simultaneous capacity.

This can invalidate the interpretation of both the installed lower bound and the capture-recapture population estimate.

**Resolution:** Estimate separate temporal cohorts where the inventory is plausibly stable. Compare within-period recapture patterns and inspect first/last appearances.

If closure cannot be justified, describe the target as cumulative accessible hardware over the observation period rather than contemporaneous installed capacity.

### **25. MATERIAL — The publication process may itself be a selection mechanism**

You are not necessarily observing every benchmark run.

You are observing benchmark runs that survived into an imported operator wiki.

Failed experiments, repeated measurements, debugging sessions and ordinary reruns may be less likely to appear in the archive.

If successful or representative runs are preferentially retained, the observed frequency spectrum may not reflect the original scheduler's allocation frequencies.

For example, systematically discarding repeated runs could inflate the singleton fraction and therefore Chao2.

**Resolution:** Inspect import manifests, run-number sequences, failed-run records and archive-retention documentation. Compare archived benchmark counts against any independently recorded execution totals.

This is an important missing bias mechanism because it operates after GPU allocation.

### **26. MATERIAL — The archive may contain historical measurements rather than newly allocated devices**

A benchmark folder could reuse previously generated profiler artifacts, even if the measurement payloads are distinct.

This would not necessarily inflate the UUID inventory. It could, however, distort the capture-occasion structure, temporal dependence and recapture frequencies.

**Resolution:** Define an occasion using the original measurement or allocation event, not the folder creation or import event. Deduplicate repeated references to the same original measurement.

## **I. What the data currently support**

## **Evidence hierarchy**

Concurrent sessions

# **16**

Ulanqab-associated

# **40**

Observed UUIDs

# **90**

### **Model-dependent population estimates**

Dashed green line: 90 observed UUIDs. Points and intervals are your reported estimates under different models, not independently validated population bounds.

Notice that the observational evidence is substantially more robust than the extrapolation. That is not a defect in the OSINT investigation. It is a limitation of what this particular observation process can identify.

## **J. Revised headline I would approve**

> Public benchmark records reveal 90 distinct GPU UUIDs attributable to NVIDIA B300 accelerators, including 66 with direct architectural or PCI evidence, 20 identified through the desensitized L20D name, and four through benchmark context. Forty are associated with Ulanqab-labelled infrastructure, and 16 directly identified devices were held by concurrent profiling sessions.
>
> Under independent uniform sampling from a closed benchmark-accessible pool, the observed records suggest approximately 249 devices, with a model-dependent 95% interval of 172–386. An incidence-based Chao2 richness estimator gives 310 (nominal interval 200–534). Alternative assumptions about unequal device accessibility produce estimates of 299–462, with larger populations remaining possible. These estimates do not establish the size of Alibaba's installed fleet or China's national inventory.

I would permit this wording provisionally, subject to the occasion-definition audit and validation of the uniform model.

I would remove the 96 from the headline entirely. It is a trivial conditional rounding calculation, not a particularly informative empirical finding. Retain it in the methods if desired.

## **K. Required work before closing Step 2**

| Priority | Required analysis                                         |
| -------- | --------------------------------------------------------- |
| P0       | Reconcile Chapman input counts                            |
| P0       | Reconcile capture-occasion definitions and counts         |
| P0       | Correct hard-floor terminology                            |
| P0       | Separate cumulative observations from installed inventory |
| P1       | Exact uniform-pool likelihood and interval                |
| P1       | Frequency-spectrum goodness-of-fit                        |
| P1       | Temporal and cluster overlap diagnostics                  |
| P1       | Estimator bias and coverage simulations                   |
| P1       | Extended heterogeneity sensitivity                        |
| P2       | Archive-selection and retention audit                     |
| P2       | Separate hardware-class evidence ledgers                  |

## **Final referee decision**

**Step 1: closed.**

**Step 2: major revisions required.**

I think you have enough evidence to publish a credible observational inventory already. You also have enough data to make model-based extrapolation scientifically interesting.

What you do not yet have is evidence that 310 is a privileged central estimate, that 200–534 captures the relevant uncertainty, or that approximately 460 represents the main upper-side risk.

My preferred final structure would be three separate results:

1. **Empirical inventory:** 90 cumulative observed identifiers, with the established evidence hierarchy.
2. **Reference population model:** an exact closed, uniform-pool likelihood estimate.
3. **Model sensitivity:** Chao2, heterogeneous allocation, temporal dependence and cluster-specific sampling, with explicit non-identifiability of the upper population bound.

The strongest paper is not necessarily the one that produces the largest estimate. It is the one that makes it exceptionally difficult for another researcher to dispute what the evidence actually establishes.
