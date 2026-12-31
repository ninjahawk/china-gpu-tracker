<div align="center">

# china-gpu-tracker

*I counted export-controlled NVIDIA GPUs in China using board IDs in public GitHub data.<br>This repository contains the analysis and the code to reproduce the lower bound.*

![Pool estimates](figures/pool_estimates.png)

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Data](https://img.shields.io/badge/Data-public_GitHub-181717?logo=github&logoColor=white)](data/raw/MANIFEST.json)
[![Reproduction](https://img.shields.io/badge/Reproduction-18%2F19_match-2ea44f)](results/reproduction.md)
[![Review](https://img.shields.io/badge/Adversarial_review-logged-e8a13c)](review/REVIEW-LOG.md)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**[📄 The original post](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)** · **[✅ Reproduction table](results/reproduction.md)** · **[📊 Sensitivity table](results/sensitivity.md)** · **[⚔️ Review log](review/REVIEW-LOG.md)**

</div>

---

<!-- national:start -->
## How many AI chips does China have?

**China has about 4.7 million training-class AI chips working on the mainland (80 % interval 3.3 to 6.7 million), with about 1,900 EFLOP/s at FP16. That equals about 1.9 million NVIDIA H100s.**

**The United States has about 13 times as much AI computing power (8 to 20 times).** If each country could put everything it has on one model, that is how much faster the US would train it.
**On the largest single cluster on record in each country, the US could train the same model about 45 times faster (16 to 74 times).**

As of 31 October 2026. The estimate rests more on assumptions than on records.

Counting cards of every size, China has about 110 million (70 to 170 million). Nine in ten are gaming cards, which are not training chips.

Last updated: 31 December 2026 (version 1.2). **[The answer on one page](national/ANSWER.md)** · **[Report](national/REPORT.md)** · **[Ledger, 302 rows](national/LEDGER.csv)** · **[Review log](national/review/REVIEW-LOG.md)** · **[Changes](national/CHANGELOG.md)**

The count combines customs data, company filings, tenders, court files, official figures and board IDs. The board-ID census below was the first of these methods. It proves single boards and says nothing about the national stock.

---
<!-- national:end -->

## Headline

> **At least 90 physically distinct NVIDIA B300 GPUs** appear by board UUID in one public snapshot
> of Alibaba's internal kernel wiki, all reporting under the disguised name "L20D": 66 with
> B300-level hardware data in the records, 20 more by the L20D name, 4 by benchmark context only.
> **40 of them sit in clusters Alibaba's own site codes place in Ulanqab**, Inner Mongolia, and 8
> more in a cluster named `sh`, most likely Shanghai. 16 were held by concurrently running
> profiling sessions.
>
> How often the same board comes back across benchmark runs gives **reference estimates of
> roughly 250–310 B300s** for the pool those runs draw from: 249 (model-conditional 95% interval
> 176–387) for a closed pool drawn uniformly, 310 by the Chao2 estimator. The records reject
> uniform allocation, though: the two benchmark pipelines share far fewer boards than uniform draws
> predict. The only simple model tested that fits that pattern, two partly shared pools, gives
> **about 380** (bootstrap 95% interval from 223, with no upper limit). The real allocation
> mechanism is unknown, and the records set no finite upper bound on the pool.

The 90 is a minimum count of boards used by one benchmarking platform at one company in October 2026.
The pool estimates describe the boards available to that platform. Neither tells us China's national
stock. The scope and limits are explained in *What this cannot see*.

---

## Overview

On 10 December 2026 a LessWrong post, *[Are Alibaba's B300s in China?](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)*,
showed that GPUs named "NVIDIA L20D" in Alibaba's open-source repositories are B300s: they report
compute capability 10.3, 148 SMs, 288 GB, and the B300's extended PCI device ID, while the base
device ID is overwritten with the L20's. Alibaba's own code calls this name "desensitized". A public
copy of Alibaba's internal kernel wiki carries the benchmark environment of every run, including
each GPU's **UUID**, its PCI bus, and the pod it ran in, whose name encodes the site (`wlcb` =
Wulanchabu/Ulanqab, Alibaba site code `na130`).

A comment under the post suggested counting UUIDs. A GPU UUID is burned into the board, so
**counting distinct UUIDs is a hard lower bound** on how many of these GPUs exist. I built this
repository to do that and check what else the records can tell us:

1. **Reproduce** every factual claim in the post from freshly fetched primary sources with my
   own parser (18 of 19 checks match; the one gap is explained below).
2. **Count** distinct UUIDs, by GPU class and by site.
3. **Translate** the count into installed hardware, conditionally, using server geometry (8 GPUs per server).
4. **Estimate** the size of the pool the benchmarks draw from with capture-recapture statistics,
   and test how the estimate changes when its assumptions fail.
5. **Extend** the same UUID method to public GitHub issues under the other disguised names the
   post lists (H200, GB200, ...).

## What the data shows

**1. Every "L20D" with full device data is the same B300 part.**
All 201 Nsight Compute device records in the wiki report the same hardware: compute capability 10.3, 148 SMs, 287,428,771,840 bytes of memory,
PCI ID `0x26BA10DE` (the L20's) with extended ID `0x3182`, which NVIDIA's own driver 580.105.08
chip list names *NVIDIA B300 SXM6 AC*; the same table lists `0x26BA` with subsystem `0x1957` as the
L20, so I checked both IDs against NVIDIA's own definitions. Memory clock × bus width gives a theoretical
7,672 GB/s (I do not use this in the analysis below).

**2. 90 distinct boards, and the census is not saturating.** 111 run–board pairs across 49
benchmark runs (44 in the 2026-10-30 wiki, 5 validation runs from 2026-10-21) landed on 90 different
UUIDs; 74 boards were seen in one run, 11 in two, 5 in three. If the pool were small, the curve below
would flatten as the same boards reappear. It barely does. The platform also allocates many boards at
once: on 29 October at 03:34 UTC, 16 profiling jobs started within
15 seconds on 16 different B300s, and all 16 profiler processes held their board at the same
moment. Each of those 16
reports the B300's own PCI ID directly.

![Discovery curve](figures/discovery_curve.png)

**3. The boards sit in 8-GPU servers in named sites.** The 38 boards with a PCI address use
exactly eight bus IDs, the layout of an 8-GPU HGX baseboard, and eight different boards share bus
`0x68`, so unless boards were swapped through one slot over time they are in at least eight
different servers. Host names put 40 boards in two Ulanqab
clusters (`asi-wlcb-lj-01`, `asi-wlcb-ai-infra-lj-01`) and 8 in `asi-sh-ai-infra-lj-01`. The 42
boards without a host name cannot be located. There is some overlap: all 5 boards seen both with
and without a host name are in Ulanqab clusters.

![Floor breakdown](figures/floor_breakdown.png)

## Results by GPU class

| Class (disguised name) | Distinct UUIDs (floor) | Where the UUIDs come from | Site attested | Documented in text (not UUID) |
|---|---:|---|---|---|
| **B300** (`L20D`) | **90** | Alibaba kernel-wiki snapshot | 40 Ulanqab, 8 `sh`, 42 not named | 16 (2 servers × 8, rtp-llm handoff) |
| **H200** (`H20D`, `H20Z`, `L20X`) | **13** | 6 public issues / PRs in 3 repositories; disguised name only, no hardware data in the posts | no | – |
| **GB200** (`L20A`) | 0 | – | – | 32 (gc-moe benchmark doc) |
| **B200** (`L20C`) | 0 | – | – | 8 (rtp-llm decode doc) |
| **H100** (`L20Z`) | 0 | – | – | 8 (gc-moe benchmark doc) |

I could assign locations only in the B300 row. The other disguised names are China-market labels, but the same
naming scheme is also used on Alibaba hardware abroad (the post notes GB300 pools in Johor), so a
disguised name alone does not prove a location. Only boards that report a disguised name are
counted; I left out 4 GB200 UUIDs in a public issue because they report the true name. Documented counts
are claims written in the same repositories. They may overlap the UUID counts, so I do not add
them together.

### How strict do you want to be?

The 90 includes all extracted boards. The table below shows the counts under different evidence
requirements, calculated from the per-board evidence ledger ([`data/derived/ledger.csv`](data/derived/ledger.csv)).

| Inclusion rule | Distinct B300 boards |
|---|---:|
| All UUIDs extracted (pipelines A and B agree) | 90 |
| In the 2026-10-30 wiki only (the post's scope) | 87 |
| With a device name, SM count or PCI id | 86 |
| With 148 SMs / CC 10.3 or the B300 PCI id | 66 |
| With the B300 extended PCI id itself | 19 |
| With a host name in a named cluster | 48 |
| Host in an Ulanqab (`wlcb`) cluster | 40 |
| Host in the `sh` cluster | 8 |
| Ulanqab host and 148 SMs / B300 PCI id | 40 |
| Held by sessions running at the same instant (29 Oct, 03:34 UTC) | 16 |

Every board with a Ulanqab host name also has direct hardware evidence (148 SMs). The
Ulanqab count therefore does not depend on the folder label.

## Method

```
public sources (fetch.py, pinned commits, sha256 + fetch time in data/raw/MANIFEST.json)
  ├─ bcacdwk/KernelSchema @2d5e8bd   kernel-wiki snapshot, 443 files with GPU records
  ├─ alibaba/rtp-llm  @e140b0a …     handoff + docs naming L20D = B300, WLCB, na130
  ├─ alibaba/atrex-kernel-agent       "B300 reporting as L20D" (DESENSITIZED)
  ├─ alibaba/gc-moe                   L20A = GB200, L20Z = H100
  ├─ NVIDIA driver 580.105.08 chip list, CUDA compute-capability table
  └─ Alibaba Cloud region table       na130 = cn-wulanchabu (Ulanqab)
        │
extract.py      JSON environment records + Nsight CSV device attributes
                + nvidia-smi rows embedded in run logs
                → observations.csv (465 rows) → gpus.csv (90 UUIDs) → hosts.csv (48 pods)
reproduce.py    19 checks of the post's claims → results/reproduction.md
census_github.py  GitHub issue search for each disguised name → github_uuids.csv
model.py        floors, server packing, capture-recapture, sensitivity → results/model.json
audit.py        second extraction, MIG/vGPU search, link and provenance checks → ledger.csv
figures.py      → figures/*.png          check_readme.py → every README number vs the outputs
```

**Identity.** A UUID (`GPU-xxxxxxxx-…`) is NVIDIA's identifier for a board. I assume the
records use these ordinary, persistent UUIDs and test that assumption in the Validation section.
I count records with the same UUID as one board, and two UUIDs as two boards. No UUID maps to more than
one PCI bus or one host, so I found no evidence of reused or synthetic IDs.

**Installed hardware (conditional).** HGX B300 servers are built as fully populated 8-GPU systems,
and Alibaba's own handoff note says "每台8×B300" (8 × B300 per machine). If the 90 boards belong to a
stable, coexisting inventory of fully populated eight-GPU servers, with no boards swapped in or out
while the runs took place, they need at least ⌈90/8⌉ = 12 servers, i.e. 96 installed B300s. The
records cannot establish those conditions for each server, so I kept this figure out of the headline.

**Pool estimate.** Each benchmark run asks the platform for GPUs and records the UUIDs it gets, so
the 49 runs are capture occasions and the boards they report form an incidence matrix (111
run–board pairs, 90 distinct boards; 74 seen in one run, 11 in two, 5 in three). I am estimating
the size of a closed pool from which these runs could have drawn their boards. That does not tell
us the size of a cluster, a site or a company's fleet.

- *Reference model.* I assume a closed pool of N boards. Each run draws its k boards (1–4) uniformly and
  independently of other runs. The number of distinct boards then has an exact distribution (new
  boards per run are hypergeometric given those already seen), which gives the maximum-likelihood
  N = 249 and an exact 95% interval of 176–387.
- *Chao2.* The bias-corrected incidence estimator,
  N̂ = S + ((m−1)/m) · Q₁(Q₁−1) / (2(Q₂+1)) = 90 + (48/49) · 74·73 / 24 ≈ 310 (nominal 95% interval
  200–534), uses only the boards seen once and twice and does not assume every board is equally likely to be
  drawn.

**Does the model hold?** I ran five checks, recorded in `results/model.json`. Each bootstrap refits N on
every simulated data set:

1. *Frequency spectrum.* At N = 249 the uniform model expects 71.7 / 15.8 / 2.5 boards seen once /
   twice / three or more times; the data show 74 / 11 / 5. With N refitted each time, a parametric
   bootstrap puts the observed distance at p = 0.04. The excess of boards seen three times is
   borderline evidence against uniform draws.
2. *Who shares boards with whom.* Pairs of runs share 26 board sightings in all. Within the
   host-less benchmarks they share as many as uniform draws predict (3 vs 3.8). Within the
   host-record benchmarks they share more (15 vs 6.8); across the two kinds of benchmark, less
   (3 vs 10.9). Over all six pairings of the three run groups the uniform model is rejected
   (p = 0.002).
3. *Which models survive.* Increasing the unevenness of board use improves the fit to the frequency spectrum
   (p = 0.09 at CV 1, 0.14 at CV 2) but cannot produce the pipeline pattern (p < 0.01 for every
   CV tried). A model of two partly shared pools, one per pipeline plus a shared part, sized from
   the data (118 boards reachable by the host-record runs, 309 by the host-less runs, about 51 by
   both), passes both checks (p = 0.10 for the pattern, 0.07 for the spectrum). Its union is 376,
   with a bootstrap 95% interval from 223 and no upper limit: in 4% of simulations one
   pipeline shows no repeats at all.
4. *Batches.* Treating the 16 simultaneous profiling arms, or the five 10-21 validation runs, as
   single draws without replacement moves Chao2 to 293–311.
5. *Recovery with a known answer.* I simulated the exact run design using pools of known size under
   five allocation mechanisms to check the direction and size of each estimator's errors:

| Allocation mechanism (simulated, true N known) | True N | Chao2: median error | Chao2: 95% coverage | Uniform MLE: median error | Uniform: 95% coverage |
|---|---:|---:|---:|---:|---:|
| uniform | 250 | -4% | 95% | +0% | 97% |
| uniform | 800 | -16% | 92% | +3% | 96% |
| uneven use (gamma CV 1) | 250 | -38% | 40% | -45% | 9% |
| uneven use (gamma CV 1) | 800 | -48% | 38% | -47% | 41% |
| sticky reuse (30% of draws repeat a recent board) | 250 | -51% | 15% | -59% | 0% |
| sticky reuse (30% of draws repeat a recent board) | 800 | -79% | 0% | -83% | 0% |
| anti-reuse (avoids last 20 boards used) | 250 | +24% | 86% | +46% | 74% |
| anti-reuse (avoids last 20 boards used) | 800 | +16% | 90% | +47% | 91% |
| two pipelines on 70%-disjoint sub-pools | 250 | -11% | 92% | -10% | 95% |
| two pipelines on 70%-disjoint sub-pools | 800 | -16% | 88% | -10% | 93% |

   In these simulations, unequal accessibility, persistent assignment and partly separate pools
   made both estimators underestimate the pool. A scheduler that avoids recently used boards made
   them overestimate it, by about a quarter for Chao2 and half for the uniform model. I don't know
   which mechanism the real scheduler uses.

**No upper limit.** If some boards are drawn far more often than others (gamma-distributed draw
rates), the same number of distinct boards is matched by 310 boards at CV 0.5, 495 at CV 1, 756 at
CV 1.5 and 1,108 at CV 2. The larger pools also fit the frequency spectrum somewhat better.
A pool of 250 easily drawn boards plus 10,000 that are drawn a thousand times less often (10,250 in total) produces almost the same records:
91 distinct boards on average and a median Chao2 of 257. Boards that the benchmark service never
schedules are invisible to any estimator built on its records.

## Validation

I used `src/audit.py` to check the extraction and look for evidence that the UUID count could be misleading (results in
[`results/audit.json`](results/audit.json)):

- **Independent second extraction.** A separate scan of every UUID-shaped string in all 4,967
  tracked files of the snapshot (3,882 distinct strings), classified only by the text around each
  one, finds exactly the same 90 GPU UUIDs. The UUIDs it rejects are agent session, run and attempt
  IDs.
- **No sign of virtual or partitioned GPUs.** I found no MIG device IDs, MIG mode fields, GPU-instance IDs,
  vGPU or hypervisor fields in the snapshot. Every board that reports an SM count reports
  all 148.
- **Stable identifiers.** 23 boards are read by two or more different tools (nvidia-smi, NVML/PyTorch,
  the scheduler, Nsight Compute) under the same UUID, and 2 boards reappear eight days apart. No UUID
  has two PCI addresses, two host names or any other conflicting attribute. Renaming that is stable
  per board would not change the count; renaming per run or per tool would have broken these matches.
- **Links verified.** All 200 Nsight records attached to a UUID report the same PCI bus as that
  UUID's own environment record.
- **No copy-and-substitute.** The 201 Nsight measurement payloads are all different.
- **Provenance.** The snapshot repository is not a fork and had 154 commits on 2026-12-10. Its
  import manifest records a byte-for-byte import (`file_content_changed: false`) of the wiki under the user-supplied
  hardware label "L20D (B300)".

## Sensitivity

The table below shows how the results change when I vary the assumptions one at a time:

| Assumption changed | Boards observed | Pool estimate | Note |
|---|---:|---:|---|
| Reference: exact uniform closed pool, all 90 boards | 90 | 249 | 95%: 176-387; 49 runs, 111 run-board pairs |
| Chao2 over the same runs | 90 | 310 | 95%: 200-534; Q1=74, Q2=11, Q3=5 |
| Ulanqab-labelled clusters only | 40 | – | observed boards; no pool estimate by site |
| 'sh' cluster only (location unverified) | 8 | – | observed boards |
| No site in the records | 42 | – | not assigned to any site |
| Drop the 4 UUIDs known only from benchmark context | 86 | 239 | exact uniform 95%: 167-375; Chao2 307 |
| Host-record benchmarks + 10-21 runs only | 51 | 117 | exact uniform 95%: 80-198; Chao2 182; 24 occasions |
| Host-less benchmarks only | 42 | 309 | exact uniform 95%: 116-1486; Chao2 220; 25 occasions |
| Two partly shared pools (pipeline A only / B only / both) | – | 376 | bootstrap 95%: 223 to no upper limit (4% of simulations unbounded); A 118, B 309, shared 51; the only tested model the overlap pattern does not reject |
| 16 simultaneous Nsight arms as one occasion | – | 311 | Chao2 95%: 200-534; 50 occasions, 111 run-board pairs, Q1=74, Q2=11, Q3=5 |
| 10-21 validation runs as one occasion | – | 293 | Chao2 95%: 192-494; 45 occasions, 110 run-board pairs, Q1=74, Q2=12, Q3=4 |
| Both of the above | – | 293 | Chao2 95%: 192-494; 46 occasions, 110 run-board pairs, Q1=74, Q2=12, Q3=4 |
| Uneven use across boards, CV 0.5 | – | 310 | N whose simulated mean distinct count is 90; PPS sampling without replacement |
| Uneven use across boards, CV 1 | – | 495 | N whose simulated mean distinct count is 90; PPS sampling without replacement |
| Uneven use across boards, CV 1.5 | – | 756 | N whose simulated mean distinct count is 90; PPS sampling without replacement |
| Uneven use across boards, CV 2 | – | 1,108 | N whose simulated mean distinct count is 90; PPS sampling without replacement |
| Mixture: 250 boards + 10,000 drawn 1,000x less often (true N = 10,250) | – | 257 | median Chao2 on simulated data; mean distinct 91 |

I generate this table with `src/model.py` as [`results/sensitivity.md`](results/sensitivity.md).

**What would make the floor wrong.** The 90 is wrong only if UUIDs are not unique per board
(virtualization layers can synthesize them, though I found no sign of that in the Validation checks), if the
snapshot was fabricated or mixes data from elsewhere (it is a third-party copy;
its records are internally consistent and match the Alibaba-owned repositories), or if L20D is not a
B300 (the extended PCI ID and compute capability rule this out). I am less certain about location:
`wlcb` = Ulanqab rests on Alibaba's own site table and dashboards; `sh` = Shanghai is an inference
from the naming pattern.

## What this cannot see

- **Everything outside one platform.** The census covers boards that one Alibaba kernel-benchmark
  service touched in October 2026 (the wiki snapshot is dated 2026-10-30; the runs that carry dates
  fall on 21 and 29 October). Production inference fleets, training clusters, other Alibaba sites
  and every other company are invisible unless they leak UUIDs too.
- **The rest of each cluster.** The pool estimate is the set of boards the benchmark scheduler can
  hand out, not the size of the Ulanqab cluster or of any site.
- **When boards arrived, or whether they stay.** UUIDs show that boards existed and ran code at a particular
  time. They do not tell me how the boards were imported or whether they are still there.
- **Classes without leaks.** H200, GB200, B200 and H100 counts are what public posts happened to
  reveal. Zero UUIDs is not zero GPUs.

## Reproduction of the original post

[`results/reproduction.md`](results/reproduction.md) lists each claim beside the result of my reproduction.
18 of 19 match exactly, including the specific UUID → PCI bus `EB` → Ulanqab host walk-through, the
"20 profile captures" and the 87 UUIDs of the 2026-10-30 wiki. There are two details to explain:

- *The September 28 PyTorch trace* is no longer in any rtp-llm commit I could fetch (the handoff
  tree was deleted). The same device properties come from the 201 Nsight records instead.
- The same snapshot holds **3 more B300 UUIDs** that the post's count does not include. They appear
  only inside `nvidia-smi` output saved by five validation runs of 2026-10-21 (in a second wiki
  folder), next to two boards that are also among the 87. Including them gives 90.

## Adversarial review

I submitted both stages to an external referee asked to look for flaws. The referee saw the full method,
numbers and code excerpts but not the repository. Two internal reviewers also had read access to the code
and raw data. I responded to each objection with a fix, a calculation or a rebuttal backed by evidence.
The full log records each objection and its status in [`review/REVIEW-LOG.md`](review/REVIEW-LOG.md). The review led to these changes:

- **The count went up.** An internal review found that the free-text pass could never match, which
  hid 3 boards seen only in `nvidia-smi` output: 87 → 90.
- **The count was stress-tested.** A second, independent extraction over every file, a per-board
  evidence ladder (90 → 86 → 66 → 19), and searches for MIG, vGPU and identifier rewriting were
  added after the referee requested them.
- **Installed-capacity claims were demoted.** "≥ 96 installed" and the site-level installed figures
  were removed from the headline; I now give 96 only with its assumptions stated.
- **The pool model was rebuilt.** I replaced Chao1 with Chao2 and the simulated uniform model with an exact
  likelihood. I added a recovery experiment with known answers and refitted bootstraps for both the
  frequency spectrum and the pattern of shared boards. Those bootstraps reject uniform
  allocation, so the headline now reports a three-pool model that fits and states
  that the records set no upper bound. I also dropped a two-source estimate that could be mistaken
  for an upper bound.

The referee closed the reproduction stage and conditionally accepted the model stage. I prepared a final
confirmation round but could not send it during this run because I reached the reviewer channel's daily
limit.

## Reproduce

Requirements: Python 3.10+, `git`, `numpy`, `matplotlib`, about 1 GB of disk for the pinned
clones. You do not need API keys.

```bash
git clone <this repo> && cd china-gpu-tracker
pip install -r requirements.txt
make            # fetch → extract → reproduce → census → model → audit → figures → check
```

`make` re-clones the repositories at their pinned commits (or verifies existing clones), then
regenerates `data/derived/`, `results/` and `figures/`, and finishes with `check_readme.py`, which
fails if any number in this README differs from the script output. The GitHub issue census uses the
stored search responses in `data/raw/github_search/`; `make refresh` re-queries the API (about 15
minutes at the unauthenticated rate limit). I use fixed seeds for all random sampling.

## Limitations

This count depends on what an operator publishes as well as how much hardware it has. The pool
estimate assumes a closed pool of boards available to the benchmark runs. I can only use runs
that were imported into the wiki. If repeated or failed runs were dropped before import, that would
inflate the share of boards seen once and push the estimate up. The intervals assume each model
is correct; they do not account for uncertainty about which model to use. I assign sites from host
names chosen by the operator. The records establish that the platform used the boards, but do not identify
their owners. The snapshot is a third-party copy. Its records are internally consistent and agree with
Alibaba's own repositories, but I cannot independently prove its authenticity. This analysis does not
establish how the hardware reached China or whether any law was broken.

## Acknowledgements

The L20D identification, the host-name decoding and the kernel-wiki source are from the post by
*agg*, *[Are Alibaba's B300s in China?](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)*
(LessWrong, 2026). The UUID lower-bound idea is from the comment under it. Source data belongs to
its owners (Alibaba's open-source repositories, the KernelSchema repository, NVIDIA, Alibaba Cloud);
I have stored only the excerpts needed to re-run the analysis in this repository.

Code licensed under MIT.
