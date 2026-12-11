# Adversarial review log

Two stages (after the reproduction, after the model), each reviewed in several rounds by an
external reasoning model instructed to act as a hostile referee. It saw the full method, numbers
and code excerpts but not the repository. Every objection is answered with a fix, a computation,
or an evidenced rebuttal. Claims by the reviewer that it "ran" something are marked UNVERIFIED
until our own run matches. Raw prompts and replies: `review/in-*.txt`, `review/out-*.md`.

## Stage 1, round 0: internal hostile review (before the external rounds)

A separate reviewer with read access to the repository and the raw data, but not to the author's
reasoning, was asked to find errors ranked by impact.

| # | Objection | Severity | Response | Status |
|---|---|---|---|---|
| 0.1 | The free-text UUID regex looked for uppercase `GPU-` in lower-cased text, so it could never match; 3 L20D UUIDs that appear only in `nvidia-smi` output of five 2026-10-21 validation runs were missed, and 2 re-sightings of known boards were lost. | MATERIAL | Confirmed by grep. Added an `nvidia-smi` row parser and a case-insensitive fallback. Census 87 → 90; installed floor 11 servers / 88 → 12 / 96; the five runs became capture occasions. | FIXED |
| 0.2 | One benchmark folder is not one independent capture: each holds 2–4 separate scheduler jobs; the 20 Nsight runs were one batch (16 launched within 15 s, overlapping); boards are re-issued within minutes. Batching biases Chao upward, quick reuse downward. The README's "Chao1 under-, never over-, estimates" was false under negative dependence. | MATERIAL | Removed the claim. Added four dependence variants (each batch merged into one draw-without-replacement occasion): Chao2 293–402. The headline now gives the central value plus this range. | FIXED |
| 0.3 | Data are presence/absence per run, so the incidence form Chao2 applies, not Chao1. | MINOR | Switched to bias-corrected Chao2 with its variance and log-normal interval. | FIXED |
| 0.4 | The Chapman two-source estimate assumes one closed pool, but the two pipelines use partly different sub-pools on different dates, which inflates it. | MINOR | Kept as a labelled upper-side scenario, excluded from the central range. | FIXED |
| 0.5 | `schema_discussion/` holds a byte-identical copy of one benchmark folder, counted as a 21st Nsight capture; the post's "20 profile captures" is a match. | MINOR | Per-run counts now use only `kernel_wiki/`. Reproduction check 8 is now MATCH (20 folders). Nsight record count 211 → 201. | FIXED |
| 0.6 | README overclaims: "each UUID maps to exactly one PCI bus" (only 38 have one); "records from 2026-10-29" (data span 10-21 to 10-29); GB200 UUIDs from an issue that reports the true model name, not a disguised one; the H200 source count was wrong. | MINOR | Reworded; GB200 true-name UUIDs excluded from the class table; H200 sources now computed (6 posts, 3 repositories). | FIXED |
| 0.7 | Floors: logic valid, but n = 90 gives ≥ 12 servers / 96. | – | Applied with 0.1. | FIXED |

## Stage 2, round 0: internal hostile review of the model (fresh reviewer, after the stage-1 fixes)

| # | Objection | Severity | Response | Status |
|---|---|---|---|---|
| 0b.1 | The "10-29 Nsight batch" variant merged every host-less benchmark (25), including five runs from 10-21 and 10-25; it deleted a genuine recapture (board `c05fb7cb`, runs 3.5 h apart). | MATERIAL | Variant removed. | FIXED |
| 0b.2 | The "overlapping timed captures" variant merged a chain of overlaps, including a board released and re-issued 73 s later; only the 16 captures running at one instant were drawn without replacement together. Merging those 16 gives Chao2 = 311, the same as baseline, so the old upper end (402) was an artefact. The real upward risks are uneven use and sub-pools. | MATERIAL | Burst now defined as the captures running at the peak-overlap instant (16). Dependence range restated as 249–311; the headline names uneven use (≈ 460) as the main upward risk. | FIXED |
| 0b.3 | "CV 0.5 (upper side)" is 299, below the central 310; `pool_estimate` docstring said median while the code matches means; interval ends snapped to a 7%-spaced grid. | MINOR | Label dropped; docstring fixed; interval ends now interpolated (176–365 → 172–386). | FIXED |
| 0b.4 | "≥ 96 installed" follows the mainland sentence but includes 42 boards with no site; `sh` = Shanghai is an inference. | MINOR | Headline now separates platform-wide (96) from Ulanqab (40 seen / ≥ 48 installed) and Ulanqab + `sh` (48 / ≥ 56); "most likely Shanghai". Added: all 5 boards seen both with and without a host name are in Ulanqab clusters. | FIXED |
| 0b.5 | "111 GPU assignments" counts distinct run–board pairs, not jobs; "20 Nsight profiles launched as one batch" overstated (16 simultaneous). | MINOR | Reworded to run–board pairs and 16 simultaneous profiles. | FIXED |
| 0b.6 | `fetch.py` reused an existing evidence archive without checking it against the pinned clone. | MINOR | The archive is now rebuilt from the clone on every run (byte-deterministic, so it shows as unchanged when it matches). | FIXED |
| 0b.7 | Checked and correct: 90 UUIDs, 12 / 96 floor, 48 site-attested, the concurrency sentence, byte-identical reruns, 51/51 README numbers. | – | – | – |

## Stage 1, round 1: external reviewer on the reproduction (`in-cgt-r1.txt` → `out-cgt-r1.md`)

37 numbered objections, 28 marked MATERIAL. Verdict: hardware identification strong, the UUID
count "plausible, not established" as a physical count, `sh` = Shanghai unverified. Priorities
named by the reviewer: 9, 10, 18, 24, 29, 33, 34. All responses were sent back in round 2 with the
audit numbers (`in-cgt-r2.txt`).

| # | Objection (short) | Response | Status |
|---|---|---|---|
| 1, 5, 34, 35 | Separate direct hardware ID from name-only and folder-only; per-UUID ledger; hierarchy of inclusion rules | `audit.py` writes `ledger.csv` (classes: 19 direct PCI id, 47 SM/CC, 20 name only, 4 folder only) and `inclusion_hierarchy.md` (90 → 87 → 86 → 66 → 19; 48 / 40 / 8 by site; 16 simultaneous). README shows the ladder. | FIXED |
| 2 | Extended PCI ID may not be in NVIDIA's table namespace | Same record's base ID + subsystem (0x26BA / 0x1957) equals NVIDIA's L20 row exactly; 0x3182 equals the B300 SXM6 AC key; corroborated by CC, SMs, memory, L2 and Alibaba's text. No public B300 reference capture exists to compare. | ADDRESSED, residual stated |
| 3 | CC 10.3 not unique | Used as corroboration only. | ACCEPTED |
| 4 | Bandwidth is theoretical | Labelled theoretical; used for nothing. | ACCEPTED |
| 6, 7, 8 | UUID ≠ physical device; MIG; vGPU | Zero MIG device IDs, MIG-mode, GPU-instance, vGPU, hypervisor fields in all 4,967 files ("MIG-0x" hits are migration work-package labels); every SM-reporting board shows all 148 SMs and full memory. | FIXED (evidence) |
| 9 | UUIDs might be desensitized too | 23 boards read by ≥ 2 tools under one UUID, 2 boards 8 days apart, 0 attribute conflicts; a stable per-board relabeling cannot change a distinct count; only per-run/per-tool regeneration would, and it would have broken these matches. Only names (and base PCI ID) are documented as desensitized. | REBUTTED with evidence |
| 10 | Prove a common overlap instant | Event sweep: 16 captures active together 03:34:40–03:35:35 UTC on 29 Oct, 16 distinct UUIDs, all with the B300 PCI id read directly. | FIXED |
| 11 | PCI buses don't count machines | Never used to count machines; only "8 UUIDs at one bus ⇒ ≥ 8 machines"; binding floor is ⌈90/8⌉. | REBUTTED |
| 12, 16 | Pods ≠ nodes; cluster names ≠ facilities | Neither is used for counting or extrapolation. | REBUTTED |
| 13 | `wlcb` = Ulanqab is indirect | Chain is Alibaba's own (dashboard `asi_wlcb_ai_infra_lj_01` → deployment `…na130…` → region table na130 = Ulanqab); README says "by Alibaba's own site code". | ADDRESSED |
| 14, 15 | `sh` unverified; hostless 42 not located | "Most likely Shanghai", counts given with and without it; the 42 are never assigned a site. | ACCEPTED |
| 17 | Access ≠ ownership | Limitations now say the records show use, not ownership. | ACCEPTED |
| 18, 19, 20 | Predicate too permissive / session_id exclusion / `or` hides conflicts | 0 session objects carry a UUID; 87 objects with both keys, 0 conflicts; 4 UUIDs only via receipts (class D). Pipeline B, which ignores the predicate, gives the same set. | FIXED (audited) |
| 21, 33 | Keyword pre-filter may miss UUIDs; need an independent pipeline | Pipeline B over every tracked file: 3,882 UUID strings → the same 90. 111 non-GPU UUIDs on GPU-mentioning lines are run/attempt IDs (15 sampled by hand). | FIXED |
| 22, 23 | Free-text and smi regex fragility | No UUID comes from unrestricted free text alone; the 3 smi-only boards come from live `nvidia-smi` query rows; pipeline B agrees. | FIXED (audited) |
| 24 | CSV ↔ UUID link is directory-only | 200/200 linked Nsight rows report the same PCI bus as the UUID's own record. | FIXED |
| 25 | 201 vs 211 inconsistency | Stale string in check 19 (counted a byte-identical copy); now generated from the same table. | FIXED |
| 26 | Keep full PCI tuples | All addresses are domain 0, device 0, function 0 (87 + 2,028 rows); recorded in `audit.json`. | FIXED |
| 27 | Order invariance / conflicting attributes | Attributes aggregated as sets; 0 conflicts. | FIXED |
| 28, 30, 31 | Authenticity, modified copies, synthetic data | 201 Nsight payloads pairwise distinct; live varying smi readings; internal consistency + Alibaba-owned repos agree. Not provable from outside; stated in Limitations. | ADDRESSED, residual stated |
| 29 | Snapshot provenance | Not a fork, 154 commits, full hash recorded; `IMPORT.json` records a byte-for-byte import labelled "L20D (B300)". | FIXED |
| 32 | Missing trace is a failure, not a substitution | Kept as NOT FOUND; README says so. | ACCEPTED |
| 36 | Don't add the documented 16 | Never added. | ALREADY SO |
| 37 | Non-random sampling (step 2) | Carried into the model review. | → STAGE 2 |

## Stage 1, round 2 (misrouted): reviewer on the audit results (`misrouted-in-cgt-r2.txt` → `misrouted-out-cgt-r2.md`)

Relay incident: this message and the next one were delivered into an unrelated reviewer thread
(a shared "last chat" file between two relay pools), so the reviewer answered without the round-1
context. Its objections were specific and self-contained, so they were acted on below, but the
round does not count; the same message was re-sent into the correct thread as round 2b.

Verdict: "The central finding is now defensible, subject to the evidence ladder and provenance
limitations." Most material objections resolved; three remained.

| # | Objection | Response | Status |
|---|---|---|---|
| R2.1 | 90 UUIDs ≠ 90 B300s by direct evidence: 66 with hardware-level evidence, 19 direct | Headline now carries the ladder (66 / 19); "B300" kept for all 90 with reasons (identical signature in all 201 device records, Alibaba's own statements, no counter-example). | FIXED (wording) + REBUTTED (label) |
| R2.2 | Installed capacity (≥ 96, ≥ 48 in Ulanqab) needs assumptions about server population | Removed from the headline as a fact; stated as conditional on full 8-GPU boards. The Ulanqab installed figure moved to the sensitivity table with its two assumptions. Rebutted the 5-server arithmetic (disjoint clusters give 4 + 2) but stated the assumption since the reviewer earlier flagged cluster aliasing. | FIXED |
| R2.3 | Same-bus argument has a temporal limit (sequential swaps through one slot) | Accepted and written into Method; the binding ⌈90/8⌉ step does not depend on it. | FIXED |
| R2.4 | "16 running" should be "16 allocated / held" | Reworded. | FIXED |

## Stage 1, round 2b: the round-2 message re-sent into the correct thread (`in-cgt-r2b.txt` → `out-cgt-r2b.md`)

Decision: "Accept Step 1 with minor revisions to the observational claims and major revisions to
the installed-capacity claims. I would not request another comprehensive extraction audit."

| # | Objection | Response | Status |
|---|---|---|---|
| 2b.1 | "≥ 96 installed" is conditional on full 8-GPU servers and a stable inventory | Stated only as a conditional ("If every server is a full 8-GPU board, the 90 imply at least 12 servers (96 B300s)"), with the conditions and the temporal caveat (90 boards seen over 21–29 Oct, not at one instant) in Method. | FIXED |
| 2b.2 | "≥ 48 installed in Ulanqab" is wrong under the model (⌈40/8⌉·8 = 40) | It relied on the two `wlcb` clusters not sharing servers, an assumption the reviewer had already questioned. All site-level installed figures removed; sites are reported as observed boards only. | FIXED |
| 2b.3 | Same-bus argument fails under sequential replacement | Accepted (already written into Method in the misrouted round); the bus step is not the binding one. | FIXED |
| 2b.4 | 4 context-only UUIDs should not be described as confirmed B300s | Headline now gives the split: 66 hardware-level, 20 by name, 4 by benchmark context only. | FIXED |
| 2b.5 | UUID-stability rebuttal not exhaustive (namespace-level pseudonyms) | Accepted as a stated assumption ("ordinary, persistent UUIDs"); reviewer marks it non-blocking. | ACCEPTED |
| 2b.6 | Allocation ≠ kernel execution | Headline: "held by concurrently running profiling sessions". | FIXED |
| 2b.7, 2b.8 | Ulanqab attribution and source authenticity | Reviewer accepts both with the stated limitations, which are in the README. | CLOSED |

Stage 1 closed: no material objection open on the reproduction.

## Stage 2, round 4: reviewer on the model (`in-cgt-r4.txt` → `out-cgt-r4.md`)

Decision: "Step 1: closed. Step 2: major revisions required." 26 objections; the reviewer withdrew
#1 itself after checking the arithmetic, and verified the Chao2 arithmetic (#4, its own code and
output reproduced ours: 310.49, 199.58–533.67).

| # | Objection | Response | Status |
|---|---|---|---|
| 2 | Chapman inputs contradict the 5 linking boards | They are different sets (n₂ = host-less 10-30 benchmarks only; 2 of the 5 linking boards come from 10-21 runs); explained. Chapman removed from all ranges and the figure. | FIXED |
| 3 | A merge cannot increase the occasion count | The 16 simultaneous boards are one arm of 16 benchmarks, so merging them adds one occasion while each benchmark keeps its other arm; every variant now publishes occasions, pairs and spectrum. | EXPLAINED + FIXED |
| 5, 6, 7 | "Hard floor" mislabels 96; drop bus/cluster terms; 40 not 48 | Table columns now "Boards observed" / "Pool estimate"; 96 only as a conditional in Method, out of the headline and class table; bus and cluster terms removed; sites as 40 / 8 / 42. | FIXED |
| 8 | H200 UUIDs need their own evidence audit | The posts carry no memory/CC/SM data; row labelled "disguised name only"; no UUID crosses classes. | FIXED |
| 9, 10 | Chao2 is not a privileged central estimate; define the estimand | Estimand defined (closed pool these runs could draw from); exact uniform MLE is the reference, Chao2 beside it; "roughly 250–310" justified by the recovery table. | FIXED, wording put back to reviewer |
| 11, 18, 19 | Occasions may be dependent; temporal and cluster structure | Pairwise overlap diagnostic: excess recapture within host-record runs (15 vs 6.8), deficit across pipelines (3 vs 10.8); per-pipeline fits (117 and 309; 426 if disjoint). Timestamps exist only for one batch, so no lag analysis. | FIXED (diagnostic) |
| 12 | Chapman is not an upper bound | Removed from ranges. | FIXED |
| 13 | Use the exact uniform likelihood | Implemented: MLE 249, exact 95% 176–387 (simulation gave 249, 172–386). | FIXED |
| 14 | Check the frequency spectrum | Expected 71.7 / 15.8 / 2.5 vs observed 74 / 11 / 5; bootstrap p = 0.14. | FIXED |
| 15 | Rejection sampler ≠ sequential PPS | Switched to sequential PPS without replacement (exponential keys). | FIXED |
| 16, 17 | CV 1 is not an upper limit; N and heterogeneity not jointly identified | CV 1.5 and 2 added (756, 1,108); the data barely discriminate; mixture demo (10,250 true → median Chao2 257). README: "the records set no upper limit". | FIXED |
| 20 | Host missingness not at random; no site extrapolation | No site-level pool estimate anywhere. | ALREADY SO |
| 21 | Intervals are model-conditional | Labelled so; envelope interval removed. | FIXED |
| 22 | Estimator recovery experiment | 5 mechanisms × 4 true sizes × 1,000 reps; table in README. Only rotation makes the estimators read high. | FIXED |
| 23 | Monte Carlo precision | Seeded; uniform results now exact. | FIXED |
| 24, 25, 26 | Closure over time; archive selection; reused artefacts | Cumulative-inventory wording; archive selection added to Limitations; occasions are original run folders with their own job IDs, all payloads distinct. | ADDRESSED |

## Stage 2, round 5 (`in-cgt-r5.txt` → `out-cgt-r5.md`)

Decision: "Step 2: conditionally accepted, pending limited revisions." Two analyses requested,
the rest wording.

| # | Objection | Response | Status |
|---|---|---|---|
| 1 | "Almost every realistic departure makes these too low" counts simulated mechanisms, not their likelihood | Replaced by the reviewer's own wording ("in these simulations ... the real mechanism is unknown"). | FIXED |
| 2 | 250–310 is a range of two reference estimates, not a central population range | Headline says "reference estimates of roughly 250–310". | FIXED |
| 3 | Bootstrap the pipeline-specific overlap pattern with N refitted | Done (4,000 reps, 6 categories, total 26 reconciles): uniform model rejected, p = 0.002. | FIXED; changes the conclusion |
| 4 | The 426 disjoint sum is not a fitted model; suggested a three-pool model | Implemented: N_union = 376, bootstrap 95% from 223 with no upper limit; the only tested model the overlap pattern does not reject (p = 0.10; spectrum p = 0.07). 426 deleted. | FIXED; new headline figure |
| 5 | Score heterogeneity scenarios on spectrum and overlaps, not just S | Done: overlap p < 0.01 at every CV; spectrum fit improves with CV. | FIXED |
| 6 | Reversing simulated biases to infer the truth is invalid | Argument deleted. | FIXED |
| 7 | The conditional 96 needs a stable-inventory condition | Condition written into the sentence itself. | FIXED |
| 8 | Overlaps should reconcile to Σ Q_r·C(r,2) = 26 | All six categories published; they sum to 26. | FIXED |
| 9 | Spectrum bootstrap should refit N | Refits now; p = 0.04 (was 0.14 with fixed N); described as a test of this statistic only. | FIXED |

## Stage 2, round 6: confirmation round (prepared, NOT sent)

`r6-prompt.txt` reports the two requested diagnostics and the wording changes and asks whether
Step 2 is closed. The relay refused it at 2026-12-11 03:36 UTC with its quota guard (6 prompts in
24 h for this reviewer pool; next slot 2026-12-11 18:46 ET). Per the project's rule a guard-blocked
step is reported, not routed around, so this round is pending. Status after round 5: Step 1 closed
by the reviewer; Step 2 "conditionally accepted, pending limited revisions", and every revision it
listed has been made (see round 5 table).

