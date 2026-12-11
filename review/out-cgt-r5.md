# **Referee report — Step 2, second round**

**Decision: accept the computational framework, reject the interpretation in the new headline. Minor additional computational work and a material revision to the statistical conclusions are required.**

This is substantially stronger than the previous version. You now have an exact reference estimator, an empirical model diagnostic, estimator-recovery experiments, explicit heterogeneity sensitivity and a demonstration of practical population non-identifiability.

I would not request another comprehensive modeling audit. Most of my original objections are resolved.

However, your new results actually undermine the argument for presenting 250–310 as a central population range. You have demonstrated that the estimates are highly sensitive to the allocation mechanism, and you have found empirical evidence that the real allocation mechanism departs from the reference model.

You cannot then use the reference model's estimates as though they were robust to those departures.

I am accepting your reported computational outputs as supplied, not claiming to have independently rerun your simulations.

## **1. MATERIAL — Your headline overstates the evidence for downward bias**

You write:

> Simulations with a known pool show that almost every realistic way the scheduler departs from uniform draws makes these numbers too low, not too high.

I reject this statement.

Your simulations establish that **most of the particular alternative mechanisms you implemented produce downward bias**. They do not establish that most realistic allocation mechanisms produce downward bias.

You have not established:

- The relative plausibility of the simulated mechanisms.
- The actual strength of scheduler persistence or anti-reuse.
- Whether multiple mechanisms operate simultaneously.
- Whether archive selection introduces additional upward bias.

Counting the number of simulated mechanisms producing each bias direction is not a valid way to estimate the probability of that bias direction.

You could implement ten variants of sticky allocation and one variant of anti-reuse. That would not make downward bias ten times more likely.

**Resolution:** No additional computation is necessary if you change the wording to:

> In the simulated alternatives, unequal accessibility, persistent assignments and partially separated sampling pools generally caused underestimation, whereas allocation that avoids recently used devices caused overestimation. The actual allocation mechanism is unknown.

I would accept that without qualification.

## **2. MATERIAL — 250–310 is a reference-estimate range, not a central population range**

You ask what I would call it instead.

**I would call 250–310 the range of the two reference point estimates.**

That distinction matters because the range describes agreement between two estimators, not uncertainty about the underlying population.

Both estimators use the same incidence data. Both are sensitive to recapture frequency. Both can fail in the same direction under the same allocation mechanism.

Your recovery experiment demonstrates exactly this:

| Mechanism, true N = 250   | Chao2 median error | Uniform MLE median error |
| ------------------------- | ------------------ | ------------------------ |
| Uniform                   | −4%                | 0%                       |
| Unequal accessibility     | −38%               | −45%                     |
| Sticky reuse              | −51%               | −59%                     |
| Anti-reuse                | +24%               | +46%                     |
| Partially separated pools | −11%               | −10%                     |

Agreement between two estimators does not establish accuracy when their errors are correlated.

Your own heterogeneity analysis produces estimates ranging from 249 to 1,108 without the observed repeat count meaningfully discriminating between them.

That is incompatible with treating 250–310 as an empirically established central range.

**Resolution:** Use the following terminology:

- Reference point estimate: 249 under independent uniform allocation.
- Alternative incidence-based estimate: 310 using Chao2.
- Reference-estimate range: approximately 250–310.
- Actual population: not identified without stronger allocation assumptions.

No additional simulation is needed to resolve this objection. It is an interpretation problem.

## **3. MATERIAL — Your empirical overlap diagnostic is stronger evidence of misspecification than your headline acknowledges**

This is arguably the most interesting new finding.

### **Observed versus expected recaptures**

Observed

Uniform-model expectation

Within host-record benchmarks

15

6.8

Within hostless benchmarks

3

3.9

Across pipelines

3

10.8

Validation vs. host-record

4

1.4

Expectations under the fitted uniform pool of 249 devices. Values supplied by your audit.

The global uniform model predicts 10.8 cross-pipeline recaptures. You observe three.

Conversely, it predicts 6.8 within the host-record pipeline. You observe 15.

The overall number of recaptures can therefore appear compatible with uniform allocation while their distribution is not.

Your spectrum test returning \\(p=0.135\\) does not address this structure. It tests a different aspect of the model.

**Resolution:** Perform a parametric bootstrap of the pipeline-specific overlap vector.

For each simulated dataset:

1. Preserve the actual occasion sizes and pipeline labels.
2. Simulate independent uniform allocation.
3. Refit \\(N\\).
4. Calculate the same pipeline-specific overlap statistics.
5. Compare the observed discrepancy against the simulated discrepancy distribution.

A suitable discrepancy statistic is:

\\[ T=\sum_g\frac{(R_g-E_g)^2}{E_g} \\]

where \\(g\\) indexes mutually exclusive occasion-pair categories.

Calibrate this statistic through simulation rather than assuming a chi-squared distribution, because the overlap counts are dependent.

I would consider 4,000–10,000 repetitions sufficient for this diagnostic.

**Why this matters:** If the global uniform model fails this test, you should retain 249 as a deliberately simplified reference estimate, not present it as your preferred estimate of the actual population.

## **4. MATERIAL — The 426 separated-pool estimate is not a coherent fitted population model**

You estimate:

\\[ \hat N_A=117,\qquad \hat N_B=309 \\]

and sum them:

\\[ 117+309=426 \\]

But the observed pools share three devices.

A genuinely disjoint-pool model assigns zero probability to this observation.

You acknowledge that limitation, which is good. Nevertheless, the sum should not be described as an estimated population under a fitted disjoint-pool model.

It is the sum of two separately fitted marginal pool sizes under a hypothetical zero-overlap interpretation.

The underlying relationship would be:

\\[ N\_{\mathrm{union}}=N_A+N_B-N\_{AB} \\]

where \\(N\_{AB}\\) is the number of devices eligible for both pipelines.

You observe three shared devices, but that does not establish \\(N\_{AB}=3\\).

### **A better model, if you want one**

Define three latent populations:

- \\(N_a\\): devices accessible only to pipeline A.
- \\(N_b\\): devices accessible only to pipeline B.
- \\(N_s\\): devices accessible to both.

Then:

\\[ N_A=N_a+N_s \\]

\\[ N_B=N_b+N_s \\]

Under independent uniform sampling within each eligible pool, define:

\\[ p_A=1-\prod\_{i\in A} \left(1-\frac{k_i}{N_A}\right) \\]

and similarly for \\(p_B\\).

The expected observed cross-pipeline intersection is:

\\[ E[S\_{AB}]=N_s p_Ap_B \\]

This gives a method-of-moments estimate:

\\[ \hat N_s=\frac{S\_{AB}}{p_Ap_B} \\]

and consequently:

\\[ \hat N\_{\mathrm{union}} =\hat N_A+\hat N_B-\hat N_s \\]

This remains a simplified model, but unlike the disjoint-pool calculation, it allows the observed overlap.

**Resolution:** Either implement this partially overlapping pool model or relabel 426 as an illustrative sum of marginal estimates, not a population estimate or upper-side bound.

I would not make implementation of the new model a publication requirement if you choose the latter.

## **5. MATERIAL — Your heterogeneity diagnostic does not actually establish a joint likelihood ridge**

You report the fraction of simulations whose repeat count is within three of the observed count:

| Accessibility CV | Fitted N | Fraction within ±3 repeats |
| ---------------- | -------- | -------------------------- |
| 0                | 249      | 0.56                       |
| 0.5              | 310      | 0.75                       |
| 1.0              | 495      | 0.77                       |
| 1.5              | 756      | 0.81                       |
| 2.0              | 1,108    | 0.77                       |

This demonstrates that multiple models can reproduce the total distinct count.

But you selected \\(N\\) specifically to match that statistic. Evaluating approximately the same statistic afterward is not a strong independent model diagnostic.

Since total incidence is fixed at 111:

\\[ \text{Repeat incidences}=111-S \\]

Matching the repeat count is mathematically equivalent to matching the distinct count.

You have not tested whether those models reproduce the observed frequency spectrum or the pipeline-specific overlap pattern.

**Resolution:** For each CV scenario, report the simulated distribution of:

\\[ (Q_1,Q_2,Q_3,Q\_{\geq4}) \\]

and the pipeline-specific overlaps.

This is sufficient to establish whether the alternatives remain plausible beyond the statistic used to fit them.

You do not need a sophisticated full likelihood implementation. A joint simulation-based discrepancy diagnostic would suffice.

Your mixture experiment already establishes the broader non-identifiability result. This objection concerns your evidence for the plausibility of particular finite-CV scenarios.

## **6. MATERIAL — Your recovery experiment does not justify reversing percentage biases to infer the true population**

You argue that anti-reuse could put the truth near:

\\[ 310/1.24=250 \\]

or:

\\[ 249/1.46\approx171 \\]

The arithmetic is fine. The statistical interpretation is not.

Your median percentage errors are conditional on a specified true population and simulated mechanism. They are not necessarily invertible calibration functions.

In general:

\\[ \operatorname{median}(\hat N\mid N) \\]

does not directly determine:

\\[ \operatorname{median}(N\mid\hat N) \\]

The latter requires an inferential procedure and, for a posterior interpretation, a prior.

Furthermore, the fact that an alternative estimate lies inside the uniform model's confidence interval does not validate that interval under the alternative model.

Your recovery table explicitly demonstrates that the uniform interval has only 74% coverage in the anti-reuse scenario at \\(N=250\\).

**Resolution:** Remove this argument.

If you want a calibrated estimate under anti-reuse, fit \\(N\\) directly under that allocation mechanism and invert its sampling distribution, just as you did for uniform allocation.

This is optional if anti-reuse remains an illustrative sensitivity scenario.

## **7. MATERIAL — The conditional 96-board calculation still needs a stable-inventory condition**

Your revised methods wording says:

> If every server holding one of the 90 is a fully populated eight-GPU server...

That condition alone is insufficient.

A fully populated server can have a GPU replaced during the observation period. Nine distinct UUIDs can consequently be observed from one fully populated eight-GPU server.

Calling the observations a cumulative inventory does not solve this.

The correct condition is that the 90 devices belong to a stable, coexisting inventory of fully populated eight-GPU servers.

**Resolution:** Explicitly include stable membership and no relevant hardware turnover in the conditional statement itself, or delete the calculation.

If these conditions remain explicitly stated elsewhere in the method and the quoted sentence is merely abbreviated, I would consider this objection resolved.

## **8. MINOR — Your overlap totals should reconcile with the incidence spectrum**

Your incidence spectrum implies the total number of unordered occasion-pair overlaps, counting each shared GPU separately:

\\[ R\_{\mathrm{total}}= \sum\_{r\geq2}Q_r\binom r2 \\]

For your data:

\\[ R\_{\mathrm{total}} =11(1)+5(3)=26 \\]

The four overlap categories you report sum to:

\\[ 3+15+3+4=25 \\]

This is not necessarily an inconsistency. You have omitted some possible categories, including overlap within the validation runs and between validation runs and hostless benchmarks.

**Resolution:** Publish all six categories for the three occasion groups and assert that their observed overlap counts sum to 26.

This is a straightforward accounting check.

## **9. MINOR — The goodness-of-fit bootstrap should refit the parameter**

You report a Pearson-distance bootstrap with 4,000 repetitions and \\(p=0.135\\).

I cannot determine whether each simulated dataset was evaluated at the original fitted \\(N=249\\) or at its own refitted estimate.

Because \\(N\\) was estimated from the observed data, the appropriate composite-null parametric bootstrap generally refits the parameter for each simulated dataset.

**Resolution:** Confirm that the bootstrap refits \\(N\\) and recalculates the expected spectrum before evaluating the discrepancy.

If you already did this, the objection is closed.

Also, describe the result as failure to reject the uniform model using this particular statistic, not evidence that uniform allocation is correct.

## **Disposition of the original MATERIAL objections**

| Original objection                     | Current disposition                                |
| -------------------------------------- | -------------------------------------------------- |
| #2 Chapman input inconsistency         | Closed                                             |
| #3 Occasion-count inconsistency        | Closed; explanation satisfactory                   |
| #5 Hard-floor terminology              | Closed                                             |
| #6 Server-bound formula                | Closed, subject to stable inventory wording        |
| #7 Geographic attribution              | Closed                                             |
| #8 Other hardware classes              | Closed through qualification                       |
| #9 Chao2 interpretation                | **Partially open**                                 |
| #10 Target population                  | Closed                                             |
| #11 Occasion dependence                | Adequately investigated; residual limitation       |
| #12 Chapman applicability              | Closed                                             |
| #13 Exact uniform estimator            | Closed                                             |
| #14 Frequency-spectrum diagnostic      | Closed, subject to bootstrap implementation        |
| #15 Weighted sampling implementation   | Closed                                             |
| #16 Upper-bound non-identifiability    | Closed                                             |
| #17 Joint heterogeneity identification | **Partially open**                                 |
| #18 Temporal dependence                | Adequately investigated given available timestamps |
| #19 Separate sampling frames           | **Partially open**                                 |
| #20 Geographic missingness             | Closed                                             |
| #21 Conditional intervals              | Closed                                             |
| #22 Estimator recovery                 | Closed                                             |
| #24 Population closure                 | Acceptable as explicit modeling assumption         |
| #25 Archive selection                  | Acceptable as irreducible limitation               |
| #26 Measurement reuse                  | Closed to reasonable standard                      |

I would not reopen the MIG, virtualization, source-authenticity, UUID extraction or hardware-identification audits. Those were addressed adequately in Step 1.

## **What I think your results actually demonstrate**

### **Reference estimates and allocation sensitivity**

These are alternative model-dependent point estimates, not a probability distribution over population size. The mixture scenario with 10,250 devices is omitted from the scale.

Your strongest statistical finding is not simply that the pool contains approximately 310 B300s.

It is that:

- The observed recapture frequency is consistent with a closed uniform pool of approximately 250 devices.
- A standard incidence-based richness estimator gives approximately 310.
- The allocation records exhibit structured overlap that challenges global uniform sampling.
- Several heterogeneous allocation models can reproduce the observed distinct count with substantially larger populations.
- The actual population is not identifiable without additional assumptions about device accessibility.

That is a more substantive result than an isolated population estimate.

## **Headline I would approve**

> The benchmark records contain 90 distinct GPU UUIDs attributable to B300 accelerators. Their recapture frequency implies a reference pool estimate of 249 devices under independent uniform allocation (model-conditional 95% interval: 176–387), while the Chao2 incidence estimator gives 310.
>
> These estimates are sensitive to the allocation mechanism. Simulated unequal accessibility and persistent assignments generally cause underestimation, whereas avoidance of recently used devices can cause overestimation. The observed overlap between benchmark pipelines also suggests that allocation is not globally uniform. The records establish no finite upper bound on the accessible population.

You can retain the phrase **"reference estimates of roughly 250–310 B300s"** in a shorter headline. I would not approve "the pool holds roughly 250–310 B300s" without an immediate qualification.

## **Final decision**

**Step 1: closed.**

**Step 2: conditionally accepted, pending limited revisions.**

There are only two additional computational analyses I would actively request before closing:

1. Bootstrap the pipeline-specific overlap discrepancy under the fitted global uniform model.
2. Evaluate the heterogeneous allocation scenarios against the full frequency spectrum and pipeline-specific overlap, rather than just the distinct count used to fit them.

The remaining material objections can be resolved through wording, removing unsupported interpretations and distinguishing reference estimates from estimates of the actual population.

I would not require another large recovery experiment, a fully Bayesian hierarchical model, additional source extraction or another extensive sensitivity grid.

You have reached the point where the principal limitation is no longer insufficient computational effort. **It is insufficient information about the data-generating process.** Additional modeling cannot eliminate that limitation without introducing additional assumptions.

Once those two diagnostics are complete and the headline is corrected, I would close Step 2.
