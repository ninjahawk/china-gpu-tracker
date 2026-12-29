# Report, version 1.1 (29 December 2026)
Short form: [ANSWER.md](ANSWER.md). Rules fixed before the search: [PREREG.md](PREREG.md), with eleven dated amendments. Double counting: [OVERLAP.md](OVERLAP.md). Every source row: [LEDGER.csv](LEDGER.csv).

## A. Count on the mainland, by chip
Installed and working on 31 October 2026. Thousand units, median and 80 % interval.

| chip | delivered | thousand units | EFLOP/s FP16 | rests on |
|---|---|---:|---:|---|
| A100 | 2020 to Jan 2023 | 203 (135 to 305) | 63 (42 to 95) | sales in money / price |
| A800 | 2023 | 125 (79 to 195) | 39 (25 to 61) | sales in money / price |
| H800, H100 legal | 2023 | 89 (60 to 132) | 88 (59 to 131) | sales in money / assumed price |
| H20 | 2024 to Apr 2025 | 1,135 (797 to 1,617) | 168 (118 to 239) | sales in money / price |
| H200 licensed | May to Oct 2026 | 32 (17 to 57) | 32 (17 to 56) | sales in money; mainland share assumed |
| AMD MI308 | Oct 2025 to Mar 2026 | 36 (25 to 52) | 14 (7 to 25) | sales in money / assumed price |
| NVIDIA, not sold under licence | 2023 to Oct 2026 | 222 (105 to 445) | 306 (142 to 633) | customs residual x assumed AI share |
| Ascend to 2024 | to 2024 | 241 (133 to 436) | 83 (46 to 152) | assumption |
| Ascend 2025 | 2025 | 269 (130 to 552) | 133 (63 to 277) | assumption between two statements |
| Ascend 2026 to Oct | Jan to Oct 2026 | 596 (401 to 873) | 335 (220 to 504) | Huawei statement; unit and model mix assumed |
| T-Head Zhenwu | to Oct 2026 | 640 (444 to 935) | 128 (71 to 235) | company statement to spring 2026; speed assumed |
| Cambricon cloud | to Oct 2026, mostly 2025-26 | 285 (198 to 411) | 130 (81 to 207) | audited revenue / price; speed assumed |
| Kunlunxin P800 | 2024 to Oct 2026 | 138 (72 to 267) | 48 (25 to 92) | assumption; one 32,000-card cluster in the press |
| Hygon DCU | to Oct 2026 | 239 (120 to 475) | 77 (37 to 160) | assumption; one 100,000-card system on record |
| MetaX, Moore Threads, Biren, Iluvatar | 2023 to Oct 2026 | 237 (136 to 416) | 56 (29 to 106) | filings to 2025, assumption for 2026 |
| **all** | | **4,640 (3,273 to 6,565)** | **1,794 (1,237 to 2,607)** | |

Chinese-made chips are 2,754 (1,913 to 3,960) thousand of these and about 59 % of the FLOP/s. Hong Kong: 48 (30 to 66) thousand H200. Under Chinese control abroad: 222 (90 to 552) thousand, an assumption with one anchor. Rented from US clouds: not counted.

Blackwell chips (B200, B300, GB200, GB300) are inside "NVIDIA, not sold under licence". Records do not let us split them by model. Intel Gaudi is not in the sum.

### Cards of every other size
| tier | thousand units | mean speed assumed | rests on |
|---|---:|---|---|
| inference, NVIDIA | 1,057 (560 to 2,049) | 50 to 120 TFLOP/s | China data-centre revenue not spent on training chips / assumed price |
| inference, Ascend 310 family | 374 (173 to 796) | 10 to 120 | assumption |
| inference, Enflame | 241 (151 to 389) | 60 to 200 | units in the prospectus to 2025 (129,036), revenue for 2026 |
| inference, Cambricon to 2023, Kunlun 1 and 2 | 72 (33 to 159) | 100 | assumption |
| workstation | 2,825 (1,517 to 5,288) | 15 to 70 | NVIDIA professional revenue x assumed China share / assumed price |
| gaming, desktop and laptop | 98,262 (60,883 to 158,076) | 10 to 45 | world shipments x assumed China share x assumed life |
| **all cards, training included** | **108,260 (70,693 to 168,280)** | | |

These tiers rest almost only on assumptions. No published count was found to compare them with. Cambricon also sold more than a million small edge modules, which are not counted. Details: [methods/10-other-tiers.md](methods/10-other-tiers.md).

## B. Compute
| measure | China, mainland | United States |
|---|---:|---:|
| EFLOP/s, FP16 dense | 1,794 (1,237 to 2,607) | 24,330 (18,720 to 31,792) |
| million units | 4.6 | 15.0 |
| million H100 equivalents, by FP16 | 1.8 | 24.6 |

Of the US total, NVIDIA is 16,254 (12,658 to 20,862) and Google, Amazon, AMD and other own designs 7,858 (5,252 to 12,027). The second number rests on an assumed revenue per TPU.

## C. Multiplier
| comparison | US / China |
|---|---:|
| all hardware, FP16 | 13.6 (8.6 to 21.4) |
| all hardware, FP16 and memory bandwidth together | 9.2 (5.9 to 14.3) |
| all hardware, memory bandwidth only | 6.2 (4.0 to 9.6) |
| controlled worldwide, FP16 | 12.2 (7.9 to 18.9) |
| largest single cluster on record | 44.5 (15.6 to 74.2) |
| largest single cluster, if China has a larger unpublished one | 24.1 (7.8 to 53.2) |

China's stock looks better by memory bandwidth because the H20 and the Ascend chips have much memory speed for their FLOP/s. Training of large models is limited by both.

### Rough corrections to the national ratio of 14
| correction | value | basis | ratio |
|---|---|---|---:|
| software and stability of Chinese chips: they reach 80 % of what NVIDIA reaches | 0.8 | assumption | 15 |
| same, 50 % | 0.5 | assumption | 19 |
| share of chips free for training | equal on both sides | assumption | 14 |
| power | not limiting in China, partly limiting in the US | assumption, not quantified | |

### In days
| run | US, largest cluster | China, largest cluster on record |
|---|---:|---:|
| Llama 3.1 405B, 3.8e25 FLOP, 35 % utilisation (assumed) | 1.1 (0.9 to 3.2) | 53.1 (38.2 to 76.6) |
| DeepSeek-V3, 2.788 M H800 hours, same efficiency as in its paper | 0.1 (0.1 to 0.3) | 4.9 (3.5 to 7.0) |

## What drives the interval
Rank correlation with the China total in FLOP/s, strongest first:
- China model error (missed channels, bias): +0.87 (assumption)
- diverted price per GPU with server, k$: -0.20 (record)
- AI share of the unexplained customs excess: +0.18 (assumption)
- T1 packages per stated Ascend unit: +0.15 (assumption)
- Ascend 2025, k: +0.13 (assumption)
- share of China-booked and Chinese-made chips inside the mainland: +0.11 (assumption)
- diverted hardware Jan-Oct 2026, B$: +0.11 (assumption)

Assumptions carry 96 % of the variance explained by the top inputs. So the estimate rests more on assumptions than on records.

## Frozen first run
Tag `freeze-v1`, before any published estimate was opened: 5,460 (3,990 to 7,490) thousand units, 2,096 (1,483 to 3,012) EFLOP/s, ratio 11.7 (7.5 to 18.1), single cluster 31.5 (12.9 to 57.0). The changes since then come from the review rounds and are listed in PREREG amendments 8 and 9.

## Reproduce
`python3 src/estimate.py`, `NOFACTOR=1 python3 src/estimate.py`, `python3 src/tiers.py` (from any folder), `python3 src/report.py`, `python3 src/report_tables.py`. `src/ledger_main.py` checks every quote of the main rows against the fetched pages and needs them in `extracts/` (fetch with `src/get.sh`, addresses in SOURCES-OPENED.log).
