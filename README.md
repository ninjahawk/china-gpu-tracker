<div align="center">

# china-gpu-tracker

*Counting export-controlled NVIDIA GPUs in China one leaked board ID at a time:<br>a reproducible lower bound from public GitHub data.*

![Pool estimates](figures/pool_estimates.png)

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Data](https://img.shields.io/badge/Data-public_GitHub-181717?logo=github&logoColor=white)](data/raw/MANIFEST.json)
[![Reproduction](https://img.shields.io/badge/Reproduction-18%2F19_match-2ea44f)](results/reproduction.md)
[![Review](https://img.shields.io/badge/Adversarial_review-logged-e8a13c)](review/REVIEW-LOG.md)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**[📄 The original post](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)** · **[✅ Reproduction table](results/reproduction.md)** · **[📊 Sensitivity table](results/sensitivity.md)** · **[⚔️ Review log](review/REVIEW-LOG.md)**

</div>

---

## Headline

> **At least 90 physically distinct NVIDIA B300 GPUs** appear by board UUID in one public snapshot
> of Alibaba's internal kernel wiki, all reporting under the disguised name "L20D": 66 with
> B300-level hardware data in the records, 20 more by the L20D name, 4 by benchmark context only.
> **40 of them sit in clusters Alibaba's own site codes place in Ulanqab**, Inner Mongolia, and 8
> more in a cluster named `sh`, most likely Shanghai. 16 were held by concurrently running
> profiling sessions. If every server is a full 8-GPU board, the 90 imply at least 12 servers
> (96 B300s).
>
> How often the same board comes back across benchmark runs says the pool those runs draw from
> holds **about 310 B300s (95% interval 200–534)**. Other ways of handling dependence between runs
> give 249 to 311. The main risk points upward: if some boards are used far more often than others,
> the pool is nearer 460.

These are floors on what one company's one benchmarking platform touched in October 2026, not an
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
   own parser (18 of 19 checks match; the one gap is explained below).
2. **Count** distinct UUIDs, by GPU class and by site.
3. **Bound** the installed hardware using server geometry (8 GPUs per server, 8 distinct PCI slots).
4. **Estimate** the size of the pool the benchmarks draw from with capture-recapture statistics,
   and stress-test that estimate against every assumption it rests on.
5. **Extend** the same UUID method to public GitHub issues under the other disguised names the
   post lists (H200, GB200, ...).

## What the data shows

**1. Every "L20D" with full device data is the same B300 part.** All 201 Nsight Compute device records in the wiki
carry one identical signature: compute capability 10.3, 148 SMs, 287,428,771,840 bytes of memory,
PCI ID `0x26BA10DE` (the L20's) with extended ID `0x3182`, which NVIDIA's own driver 580.105.08
chip list names *NVIDIA B300 SXM6 AC*; the same table lists `0x26BA` with subsystem `0x1957` as the
L20, so both IDs are read in NVIDIA's own namespace. Memory clock × bus width gives a theoretical
7,672 GB/s (used for nothing below).

**2. 90 distinct boards, and the census is not saturating.** 111 run–board pairs across 49
benchmark runs (44 in the 2026-10-30 wiki, 5 validation runs from 2026-10-21) landed on 90 different
UUIDs; 74 boards were seen in one run, 11 in two, 5 in three. If the pool were small, the curve below
would bend flat as boards repeat. It barely bends. The platform
also hands out many boards at once: on 29 October at 03:34 UTC, 16 profiling jobs started within
15 seconds on 16 different B300s, and all 16 profiler processes held their board at the same
moment. Each of those 16
reports the B300's own PCI ID directly.

![Discovery curve](figures/discovery_curve.png)

**3. The boards sit in real 8-GPU servers in named sites.** The 38 boards with a PCI address use
exactly eight bus IDs, the layout of an 8-GPU HGX baseboard, and eight different boards share bus
`0x68`, so they are in at least eight different servers. Host names put 40 boards in two Ulanqab
clusters (`asi-wlcb-lj-01`, `asi-wlcb-ai-infra-lj-01`) and 8 in `asi-sh-ai-infra-lj-01`. The 42
boards without a host name are not placed, but the pools are linked: all 5 boards seen both with
and without a host name are in Ulanqab clusters.

![Floor breakdown](figures/floor_breakdown.png)

## Results by GPU class

| Class (disguised name) | Hard floor: distinct UUIDs | Where the UUIDs come from | Site attested | Documented in text (not UUID) |
|---|---:|---|---|---|
| **B300** (`L20D`) | **90** (≥ 96 installed) | Alibaba kernel-wiki snapshot | 40 Ulanqab, 8 `sh`, 42 not named | 16 (2 servers × 8, rtp-llm handoff) |
| **H200** (`H20D`, `H20Z`, `L20X`) | **13** | 6 public issues / PRs in 3 repositories | no | – |
| **GB200** (`L20A`) | 0 | – | – | 32 (gc-moe benchmark doc) |
| **B200** (`L20C`) | 0 | – | – | 8 (rtp-llm decode doc) |
| **H100** (`L20Z`) | 0 | – | – | 8 (gc-moe benchmark doc) |

Only the B300 row is located. The other disguised names are China-market labels, but the same
naming scheme is also used on Alibaba hardware abroad (the post notes GB300 pools in Johor), so a
disguised name alone does not prove a location. Only boards that report a disguised name are
counted; 4 GB200 UUIDs in a public issue that report the true name are left out. Documented counts
are text claims in the same repositories and may overlap the UUID counts; they are never added to
them.

### How strict do you want to be?

The 90 is the broadest of a ladder of counts. Each rung adds a requirement; every rung is
generated from the per-board evidence ledger ([`data/derived/ledger.csv`](data/derived/ledger.csv)).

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
| Running at the same instant (29 Oct, 03:34 UTC) | 16 |

Every board with a Ulanqab host name also carries direct hardware evidence (148 SMs), so the
Ulanqab figure does not lean on the folder-level label.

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

**Identity.** A UUID (`GPU-xxxxxxxx-…`) is NVIDIA's per-board identifier, and the count assumes the
records carry these ordinary, persistent UUIDs (the Validation section tests this). Two records with the same
UUID are one board; two UUIDs are two boards. No UUID maps to more than one PCI bus or more than
one host, so there is no sign of reused or synthetic IDs.

**Installed floor.** HGX B300 servers hold 8 GPUs (the rtp-llm handoff says "每台8×B300", 8 × B300
per machine). 90 boards need at least ⌈90/8⌉ = 12 servers; the 8 boards on bus `0x68` need at least 8;
the three clusters need at least 4 + 2 + 1 = 7. The binding constraint is 12 servers, so at least 96
B300s are installed. This step is conditional: it assumes every server is a full 8-GPU B300 board,
which is how HGX B300 systems ship and what Alibaba's notes and the eight observed PCI slots show,
but which the records cannot prove server by server. The bus argument also assumes the eight boards
on `0x68` were not swapped through one slot over time; the binding ⌈90/8⌉ step does not need it. Both
steps also treat the 90 boards, seen between 21 and 29 October, as one inventory rather than boards
present at a single instant.

**Pool estimate.** Each benchmark run asks the platform for GPUs and records the UUIDs it got.
Treating each of the 49 runs as a capture occasion, the number of boards seen in exactly one run
(Q₁ = 74) and in exactly two (Q₂ = 11) gives the bias-corrected Chao2 estimate for incidence data

  N̂ = S + ((m−1)/m) · Q₁(Q₁−1) / (2(Q₂+1)) = 90 + (48/49) · 74·73 / 24 ≈ 310,

with Chao's log-normal 95% interval 200–534. With independent runs, Chao2 errs low when some boards
are drawn more often than others. The runs are not fully independent, though. On 29 October 16
Nsight profiles ran on 16 boards at the same moment; jobs that run at once cannot share a board, which
removes repeats and pushes the estimate up. Boards are also handed out again within minutes of
release, which adds repeats and pushes it down. Merging the 16 simultaneous captures into one
draw-without-replacement occasion, or the five 10-21 validation runs into one, moves Chao2 to between
293 and 311. A direct simulation of the run design, in which every run draws its 1–4 boards
uniformly from N, gives 249 (95% interval 172–386). Two further scenarios sit on the upper side and
are reported separately: uneven use across boards (462 at CV 1.0) and a two-source Chapman estimate
that treats the two benchmark pipelines as independent samples (526). The pipelines partly draw from
different sub-pools, which inflates the second.

## Validation

`src/audit.py` runs the checks a skeptical reader would ask for (results in
[`results/audit.json`](results/audit.json)):

- **Independent second extraction.** A separate scan of every UUID-shaped string in all 4,967
  tracked files of the snapshot (3,882 distinct strings), classified only by the text around each
  one, finds exactly the same 90 GPU UUIDs. The UUIDs it rejects are agent session, run and attempt
  IDs.
- **No sign of virtual or partitioned GPUs.** No MIG device IDs, MIG mode fields, GPU-instance IDs,
  vGPU or hypervisor fields anywhere in the snapshot; every board that reports an SM count reports
  all 148.
- **Stable identifiers.** 23 boards are read by two or more different tools (nvidia-smi, NVML/PyTorch,
  the scheduler, Nsight Compute) under the same UUID, and 2 boards reappear eight days apart. No UUID
  has two PCI addresses, two host names or any other conflicting attribute. Renaming that is stable
  per board would not change the count; renaming per run or per tool would have broken these matches.
- **Links verified.** All 200 Nsight records attached to a UUID report the same PCI bus as that
  UUID's own environment record.
- **No copy-and-substitute.** The 201 Nsight measurement payloads are all different.
- **Provenance.** The snapshot repository is not a fork and had 154 commits on 2026-12-10. Its import manifest
  records a byte-for-byte import (`file_content_changed: false`) of the wiki under the user-supplied
  hardware label "L20D (B300)".

## Sensitivity

Every number above rests on a stated assumption. Changing one at a time:

| Assumption changed | Hard floor | Central (pool) |
|---|---:|---:|
| Baseline | 96 | 310 |
| Servers not fully populated, or not 8-GPU | 90 | 310 |
| Only site-attested boards count as "in China" | 48 | – |
| `sh` is not a mainland site | 40 | – |
| Drop the 4 UUIDs with no device name / SM count | 88 | 307 |
| 16 simultaneously running Nsight captures as one occasion | – | 311 |
| 10-21 validation runs as one occasion | – | 293 |
| Both of the above | – | 293 |
| Uniform pool, simulated run design | – | 249 |
| Uneven use across boards, CV 0.5 | – | 299 |
| Uneven use across boards, CV 1.0 (upper side) | – | 462 |
| Two pipelines as independent samples, Chapman (upper side) | – | 526 |

Full table with notes: [`results/sensitivity.md`](results/sensitivity.md).

**What would make the floor wrong.** The 90 is wrong only if UUIDs are not unique per board
(virtualization layers can synthesize them; we see no duplicate-bus or multi-host UUIDs that would
indicate it), if the snapshot was fabricated or mixes data from elsewhere (it is a third-party copy;
its records are internally consistent and match the Alibaba-owned repositories), or if L20D is not a
B300 (ruled out by the extended PCI ID and compute capability). The location claim is weaker:
`wlcb` = Ulanqab rests on Alibaba's own site table and dashboards; `sh` = Shanghai is an inference
from the naming pattern.

## What this cannot see

- **Everything outside one platform.** The census covers boards that one Alibaba kernel-benchmark
  service touched between 21 and 29 October 2026 (the wiki snapshot is dated 2026-10-30). Production inference fleets, training
  clusters, other Alibaba sites, and every other company are invisible unless they leak UUIDs too.
- **The rest of each cluster.** The pool estimate is the set of boards the benchmark scheduler can
  hand out, not the size of the Ulanqab cluster. A dev pool is usually a small slice of a site.
- **When boards arrived, or whether they stay.** UUIDs show boards existed and ran code at a time;
  not how they were imported, or whether they are still there.
- **Classes without leaks.** H200, GB200, B200 and H100 counts are what public posts happened to
  reveal. Zero UUIDs is not zero GPUs.

## Reproduction of the original post

[`results/reproduction.md`](results/reproduction.md) lists each claim beside what our run finds.
18 of 19 match exactly, including the specific UUID → PCI bus `EB` → Ulanqab host walk-through, the
"20 profile captures" and the 87 UUIDs of the 2026-10-30 wiki. Two points go beyond a match:

- *The September 28 PyTorch trace* is no longer in any rtp-llm commit we could fetch (the handoff
  tree was deleted). The same device properties come from the 201 Nsight records instead.
- The same snapshot holds **3 more B300 UUIDs** that the post's count does not include. They appear
  only inside `nvidia-smi` output saved by five validation runs of 2026-10-21 (in a second wiki
  folder), next to two boards that are also among the 87. Including them gives 90.

## Adversarial review

ADVERSARIAL_REVIEW_PLACEHOLDER

## Reproduce

Requirements: Python 3.10+, `git`, `numpy`, `matplotlib`, about 1 GB of disk for the pinned
clones. No API keys.

```bash
git clone <this repo> && cd china-gpu-tracker
pip install -r requirements.txt
make            # fetch → extract → reproduce → census → model → audit → figures → check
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
to a few servers would make 310 an underestimate, while one that deliberately rotates through boards
would make it an overestimate. All site attributions come from host names chosen by the operator.
The records show that the platform used these boards, not who owns them. The snapshot is a
third-party copy: it is internally consistent and agrees with Alibaba's own repositories, but its
authenticity cannot be proven from the outside. Nothing here says how the hardware reached China or
whether any law was broken.

## Acknowledgements

The L20D identification, the host-name decoding and the kernel-wiki source are from the post by
*agg*, *[Are Alibaba's B300s in China?](https://www.lesswrong.com/posts/HEDCE4bbWJymkg4yv/are-alibaba-s-b300s-in-china)*
(LessWrong, 2026). The UUID lower-bound idea is from the comment under it. Source data belongs to
its owners (Alibaba's open-source repositories, the KernelSchema repository, NVIDIA, Alibaba Cloud);
this repository stores only the excerpts needed to re-run the analysis.

Code licensed under MIT.
