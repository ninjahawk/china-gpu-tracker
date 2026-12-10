<div align="center">

# china-gpu-tracker

*Counting export-controlled NVIDIA GPUs in China one leaked board ID at a time:<br>a reproducible lower bound from public GitHub data.*

![Pool estimates](figures/pool_estimates.png)

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Data](https://img.shields.io/badge/Data-public_GitHub-181717?logo=github&logoColor=white)](data/raw/MANIFEST.json)
[![Reproduction](https://img.shields.io/badge/Reproduction-17%2F19_match-2ea44f)](results/reproduction.md)
[![Review](https://img.shields.io/badge/Adversarial_review-logged-e8a13c)](review/REVIEW-LOG.md)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**[📄 The original post](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)** · **[✅ Reproduction table](results/reproduction.md)** · **[📊 Sensitivity table](results/sensitivity.md)** · **[⚔️ Review log](review/REVIEW-LOG.md)**

</div>

---

## Headline

> **At least 87 physically distinct NVIDIA B300 GPUs** appear by board UUID in one public snapshot
> of Alibaba's internal kernel wiki, all reporting under the disguised name "L20D". 48 of them are
> attributed by host name to mainland clusters (40 in Ulanqab, Inner Mongolia; 8 in an `sh` cluster).
> Because they sit in 8-GPU servers, at least **11 servers / 88 B300s** must be installed.
>
> How often the same board comes back across benchmarks says the pool those benchmarks draw from
> holds **about 280 B300s (95% range 185–479)**, and more if some boards are used more than others.

These are floors on what one company's one benchmarking platform touched over a few weeks, not an
estimate of China's national stock. Read *What this cannot see* before quoting them.

---

## Overview

On 10 December 2026 a LessWrong post, *[Are Alibaba's B300s in China?](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)*,
showed that GPUs named "NVIDIA L20D" in Alibaba's open-source repositories are B300s: they report
compute capability 10.3, 148 SMs, 288 GB, and the B300's extended PCI device ID, while the base
device ID is overwritten with the L20's. Alibaba's own code calls this name "desensitized". A public
copy of Alibaba's internal kernel wiki carries the benchmark environment of every run, including
each GPU's **UUID**, its PCI bus, and the pod it ran in, whose name encodes the site (`wlcb` =
Wulanchabu/Ulanqab, Alibaba site code `na130`).

A comment under the post suggested the obvious next step: a GPU UUID is burned into the board, so
**counting distinct UUIDs is a hard lower bound** on how many of these GPUs exist. This repository
does that, end to end:

1. **Reproduce** every factual claim in the post from the primary sources, fetched fresh, with our
   own parser (17 of 19 checks match; the two gaps are explained below).
2. **Count** distinct UUIDs, by GPU class and by site.
3. **Bound** the installed hardware using server geometry (8 GPUs per server, 8 distinct PCI slots).
4. **Estimate** the size of the pool the benchmarks draw from with capture-recapture statistics,
   and stress-test that estimate against every assumption it rests on.
5. **Extend** the same UUID method to public GitHub issues under the other disguised names the
   post lists (H200, GB200, ...).

## What the data shows

**1. Every "L20D" is the same B300 part.** All 211 Nsight Compute device records in the snapshot
carry one identical signature: compute capability 10.3, 148 SMs, 287,428,771,840 bytes of memory,
PCI ID `0x26BA10DE` (the L20's) with extended ID `0x3182`, which NVIDIA's own driver 580.105.08
chip list names *NVIDIA B300 SXM6 AC*. Memory clock × bus width gives 7,672 GB/s.

**2. 87 distinct boards, and the census is not saturating.** 105 GPU assignments across 44
benchmarks landed on 87 different UUIDs; 72 boards were seen once, 12 twice, 3 three times. If the
pool were small, the curve below would bend flat as boards repeat. It barely bends. The platform
also hands out many boards at once: on 29 October at 03:34 UTC, 16 profiling jobs started within
15 seconds on 16 different B300s, and all 16 were running at the same moment.

![Discovery curve](figures/discovery_curve.png)

**3. The boards sit in real 8-GPU servers in named sites.** The 38 boards with a PCI address use
exactly eight bus IDs, the layout of an 8-GPU HGX baseboard, and eight different boards share bus
`0x68`, so they are in at least eight different servers. Host names put 40 boards in two Ulanqab
clusters (`asi-wlcb-lj-01`, `asi-wlcb-ai-infra-lj-01`) and 8 in `asi-sh-ai-infra-lj-01`.

![Floor breakdown](figures/floor_breakdown.png)

## Results by GPU class

| Class (disguised name) | Hard floor: distinct UUIDs | Where the UUIDs come from | Site attested | Documented in text (not UUID) |
|---|---:|---|---|---|
| **B300** (`L20D`) | **87** (≥ 88 installed) | Alibaba kernel-wiki snapshot | 40 Ulanqab, 8 `sh`, 39 not named | 16 (2 servers × 8, rtp-llm handoff) |
| **H200** (`H20D`, `H20Z`, `L20X`) | **13** | 4 public issues / PRs (vLLM, vLLM-Omni) | no | – |
| **GB200** (`L20A`) | **4** | 1 public issue (dcgm-exporter) | no | 32 (gc-moe benchmark doc) |
| **B200** (`L20C`) | 0 | – | – | 8 (rtp-llm decode doc) |
| **H100** (`L20Z`) | 0 | – | – | 8 (gc-moe benchmark doc) |

Only the B300 row is located. The other disguised names are China-market labels, but the same
naming scheme is also used on Alibaba hardware abroad (the post notes GB300 pools in Johor), so a
disguised name alone does not prove a location. Documented counts are text claims in the same
repositories and may overlap the UUID counts; they are never added to them.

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
                → observations.csv (441 rows) → gpus.csv (87 UUIDs) → hosts.csv (48 pods)
reproduce.py    19 checks of the post's claims → results/reproduction.md
census_github.py  GitHub issue search for each disguised name → github_uuids.csv
model.py        floors, server packing, capture-recapture, sensitivity → results/model.json
figures.py      → figures/*.png          check_readme.py → every README number vs model.json
```

**Identity.** A UUID (`GPU-xxxxxxxx-…`) is NVIDIA's per-board identifier. Two records with the same
UUID are one board; two UUIDs are two boards. Each of the 87 UUIDs maps to exactly one PCI bus and at
most one host, so there is no sign of reused or synthetic IDs.

**Installed floor.** HGX B300 servers hold 8 GPUs (the rtp-llm handoff says "每台8×B300", 8 × B300
per machine). 87 boards need at least ⌈87/8⌉ = 11 servers; the 8 boards on bus `0x68` need at least 8;
the three clusters need at least 4 + 2 + 1 = 7. The binding constraint is 11 servers, so at least 88
B300s are installed.

**Pool estimate.** Each benchmark asks the platform for GPUs and records the UUIDs it got. Treating
each of the 44 benchmarks as a capture occasion, the number of boards seen once (f₁ = 72) and twice
(f₂ = 12) gives the bias-corrected Chao1 estimate

  N̂ = S + f₁(f₁−1) / (2(f₂+1)) = 87 + 72·71 / 26 ≈ 284,

with Chao's log-normal 95% interval 185–479. Chao1 is the standard choice here because it is a
*lower-bound-type* estimator: when some boards are drawn more often than others it under-, never
over-, estimates. A direct simulation of the benchmark design (each benchmark draws its 2–4 boards
uniformly from N) gives 265 (193–429). Letting draw propensities vary across boards raises the
estimate (325 at CV 0.5, 496 at CV 1.0), and treating the two benchmark pipelines in the wiki as
two independent samples (48 and 42 boards, 3 in common) gives 526 (264–1176).

## Sensitivity

Every number above rests on a stated assumption. Changing one at a time:

| Assumption changed | Hard floor | Central (pool) |
|---|---:|---:|
| Baseline | 88 | 284 |
| Servers not fully populated, or not 8-GPU | 87 | 284 |
| Only site-attested boards count as "in China" | 48 | – |
| `sh` is not a mainland site | 40 | – |
| Drop the 4 UUIDs with no device name / SM count | 88 | 278 |
| Host-record benchmarks only | – | 154 |
| Device-record benchmarks only | – | 227 |
| Overlapping timed captures as one draw (no repeats inside it) | – | 306 |
| Uniform pool (all boards equally likely) | – | 265 |
| Uneven use, CV 0.5 | – | 325 |
| Uneven use, CV 1.0 | – | 496 |
| Two pipelines as independent samples (Chapman) | – | 526 |

Full table with notes: [`results/sensitivity.md`](results/sensitivity.md).

**What would make the floor wrong.** The 87 is wrong only if UUIDs are not unique per board
(virtualization layers can synthesize them; we see no duplicate-bus or multi-host UUIDs that would
indicate it), if the snapshot was fabricated or mixes data from elsewhere (it is a third-party copy;
its records are internally consistent and match the Alibaba-owned repositories), or if L20D is not a
B300 (ruled out by the extended PCI ID and compute capability). The location claim is weaker:
`wlcb` = Ulanqab rests on Alibaba's own site table and dashboards; `sh` = Shanghai is an inference
from the naming pattern.

## What this cannot see

- **Everything outside one platform.** The census covers boards that one Alibaba kernel-benchmark
  service touched in late October 2026 (the snapshot is dated 2026-10-30; the timestamped records are from 2026-10-29). Production inference fleets, training
  clusters, other Alibaba sites, and every other company are invisible unless they leak UUIDs too.
- **The rest of each cluster.** The pool estimate is the set of boards the benchmark scheduler can
  hand out, not the size of the Ulanqab cluster. A dev pool is usually a small slice of a site.
- **When boards arrived, or whether they stay.** UUIDs show boards existed and ran code at a time;
  not how they were imported, or whether they are still there.
- **Classes without leaks.** H200, GB200, B200 and H100 counts are what public posts happened to
  reveal. Zero UUIDs is not zero GPUs.

## Reproduction of the original post

[`results/reproduction.md`](results/reproduction.md) lists each claim beside what our run finds.
17 of 19 match exactly, including the specific UUID → PCI bus `EB` → Ulanqab host walk-through and
the 87-UUID count. Two do not match exactly:

- *"20 profile captures"*: we find 22 Nsight capture folders (21 in the 2026-10-30 wiki, 1 in the
  2026-10-19 wiki) and 21 records with completion timestamps; the post's wording is ambiguous.
- *The September 28 PyTorch trace* is no longer in any rtp-llm commit we could fetch (the handoff
  tree was deleted). The same device properties come from the 211 Nsight records instead.

## Adversarial review

ADVERSARIAL_REVIEW_PLACEHOLDER

## Reproduce

Requirements: Python 3.10+, `git`, `numpy`, `matplotlib`, about 1 GB of disk for the pinned
clones. No API keys.

```bash
git clone <this repo> && cd china-gpu-tracker
pip install -r requirements.txt
make            # fetch → extract → reproduce → census → model → figures → check
```

`make` re-clones the repositories at their pinned commits (or verifies existing clones), then
regenerates `data/derived/`, `results/` and `figures/`, and finishes with `check_readme.py`, which
fails if any number in this README differs from the script output. The GitHub issue census uses the
stored search responses in `data/raw/github_search/`; `make refresh` re-queries the API (about 15
minutes at the unauthenticated rate limit). All randomness is seeded.

## Limitations

A lower bound from leaks measures carelessness as much as hardware: the count rises with how much
an operator publishes, not only with how much it owns. The pool estimate assumes the benchmark
scheduler draws boards without regard to what earlier benchmarks used; a scheduler that pins jobs
to a few servers would make 284 an underestimate, while one that deliberately rotates through boards
would make it an overestimate. All site attributions come from host names chosen by the operator.
Nothing here says how the hardware reached China or whether any law was broken.

## Acknowledgements

The L20D identification, the host-name decoding and the kernel-wiki source are from the post by
*agg*, *[Are Alibaba's B300s in China?](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)*
(LessWrong, 2026). The UUID lower-bound idea is from the comment under it. Source data belongs to
its owners (Alibaba's open-source repositories, the KernelSchema repository, NVIDIA, Alibaba Cloud);
this repository stores only the excerpts needed to re-run the analysis.

Code licensed under MIT.
