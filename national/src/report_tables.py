#!/usr/bin/env python3
"""Writes REPORT.md from data/estimate.json."""
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..'); j=json.load(open('data/estimate.json')); t=json.load(open('data/tiers.json')); fz=json.load(open('data/frozen-v1/estimate.json')); B=j['by_chip']
f=lambda v:f'{v[1]:,.0f} ({v[0]:,.0f} to {v[2]:,.0f})'; g=lambda v:f'{v[1]:.1f} ({v[0]:.1f} to {v[2]:.1f})'
when={'A100 (2020-Jan 2023)':'2020 to Jan 2023','A800 (FY24)':'2023','H800, H100 legal (FY24)':'2023','H20':'2024 to Apr 2025','H200 licensed':'May to Oct 2026','AMD MI308':'Oct 2025 to Mar 2026','NVIDIA, not sold under licence':'2023 to Oct 2026','Ascend to 2024':'to 2024','Ascend 2025':'2025','Ascend 2026 to Oct':'Jan to Oct 2026','T-Head Zhenwu':'to Oct 2026','Cambricon cloud':'to Oct 2026, mostly 2025-26','Kunlunxin P800':'2024 to Oct 2026','Hygon DCU':'to Oct 2026','MetaX, Moore Threads, Biren, Iluvatar':'2023 to Oct 2026'}
base={'A100 (2020-Jan 2023)':'sales in money / price','A800 (FY24)':'sales in money / price','H800, H100 legal (FY24)':'sales in money / assumed price','H20':'sales in money / price','H200 licensed':'units stated under oath; mainland share assumed','AMD MI308':'sales in money / assumed price','NVIDIA, not sold under licence':'customs residual x assumed AI share','Ascend to 2024':'assumption','Ascend 2025':'assumption between two statements','Ascend 2026 to Oct':'Huawei statement; unit and model mix assumed','T-Head Zhenwu':'company statement to spring 2026; speed assumed','Cambricon cloud':'audited revenue / price; speed assumed','Kunlunxin P800':'assumption; one 32,000-card cluster in the press','Hygon DCU':'assumption; one 100,000-card system on record','MetaX, Moore Threads, Biren, Iluvatar':'filings to 2025, assumption for 2026'}
m1=j['M1'][1]; ds=j['domestic_share_EF'][1]
eff=lambda e: m1/(1-ds*(1-e))
body=f"""# Report, version 1.2 (31 December 2026)
Short form: [ANSWER.md](ANSWER.md). Rules fixed before the search: [PREREG.md](PREREG.md), with fifteen dated amendments. Double counting: [OVERLAP.md](OVERLAP.md). Every source row: [LEDGER.csv](LEDGER.csv).

## A. Count on the mainland, by chip
Installed and working on 31 October 2026. Thousand units, median and 80 % interval.

| chip | delivered | thousand units | EFLOP/s FP16 | rests on |
|---|---|---:|---:|---|
"""+'\n'.join(f"| {k.split(' (')[0]} | {when[k]} | {f(B[k]['units_k'])} | {f(B[k]['EF'])} | {base[k]} |" for k in B)+f"""
| **all** | | **{f(j['china_units_k'])}** | **{f(j['china_EF_fp16'])}** | |

Chinese-made chips are {f(j['domestic_units_k'])} thousand of these and about {100*ds:.0f} % of the FLOP/s. Hong Kong: {f(j['hk_units_k'])} thousand H200. Under Chinese control abroad: {f(j['abroad_units_k'])} thousand, an assumption with one anchor. Rented from US clouds: not counted.

Blackwell chips (B200, B300, GB200, GB300) are inside "NVIDIA, not sold under licence". Records do not let us split them by model. Intel Gaudi is not in the sum.

### Cards of every other size
| tier | thousand units | mean speed assumed | rests on |
|---|---:|---|---|
| inference, NVIDIA | {f(t['T2_nvidia_k'])} | 50 to 120 TFLOP/s | China data-centre revenue not spent on training chips / assumed price |
| inference, Ascend 310 family | {f(t['T2_ascend310_k'])} | 10 to 120 | assumption |
| inference, Enflame | {f(t['T2_enflame_k'])} | 60 to 200 | units in the prospectus to 2025 (129,036), revenue for 2026 |
| inference, Cambricon to 2023, Kunlun 1 and 2 | {f(t['T2_other_k'])} | 100 | assumption |
| workstation | {f(t['T3_k'])} | 15 to 70 | NVIDIA professional revenue x assumed China share / assumed price |
| gaming, desktop and laptop | {f(t['T4_k'])} | 10 to 45 | world shipments x assumed China share x assumed life |
| **all cards, training included** | **{f(t['total_k'])}** | | |

These tiers rest almost only on assumptions. No published count was found to compare them with. Cambricon also sold more than a million small edge modules, which are not counted. Details: [methods/10-other-tiers.md](methods/10-other-tiers.md).

## B. Compute
| measure | China, mainland | United States |
|---|---:|---:|
| EFLOP/s, FP16 dense | {f(j['china_EF_fp16'])} | {f(j['us_EF_fp16'])} |
| million units | {j['china_units_k'][1]/1e3:.1f} | {j['us_units_k'][1]/1e3:.1f} |
| million H100 equivalents, by FP16 | {j['china_H100e_k'][1]/1e3:.1f} | {j['us_H100e_k'][1]/1e3:.1f} |

Of the US total, NVIDIA is {f(j['us_nvidia_EF'])} and Google, Amazon, AMD and other own designs {f(j['us_custom_EF'])}. The second number rests on an assumed revenue per TPU.

## C. Multiplier
| comparison | US / China |
|---|---:|
| all hardware, FP16 | {g(j['M1'])} |
| all hardware, FP16 and memory bandwidth together | {g(j['M1_geo'])} |
| all hardware, memory bandwidth only | {g(j['M1_memory'])} |
| controlled worldwide, FP16 | {g(j['M1_controlled'])} |
| largest single cluster on record | {g(j['M2'])} |
| largest single cluster, if China has a larger unpublished one | {g(j['M2_if_unrecorded_larger_cluster'])} |

China's stock looks better by memory bandwidth because the H20 and the Ascend chips have much memory speed for their FLOP/s. Training of large models is limited by both.

### Rough corrections to the national ratio of {m1:.0f}
| correction | value | basis | ratio |
|---|---|---|---:|
| software and stability of Chinese chips: they reach 80 % of what NVIDIA reaches | 0.8 | assumption | {eff(.8):.0f} |
| same, 50 % | 0.5 | assumption | {eff(.5):.0f} |
| share of chips free for training | equal on both sides | assumption | {m1:.0f} |
| power | not limiting in China, partly limiting in the US | assumption, not quantified | |

### In days
| run | US, largest cluster | China, largest cluster on record |
|---|---:|---:|
| Llama 3.1 405B, 3.8e25 FLOP, 35 % utilisation (assumed) | {g(j['days_llama_one_us'])} | {g(j['days_llama_one_cn'])} |
| DeepSeek-V3, 2.788 M H800 hours, same efficiency as in its paper | {g(j['DeepSeek_V3_days_us'])} | {g(j['DeepSeek_V3_days_cn'])} |

## What drives the interval
Rank correlation with the China total in FLOP/s, strongest first:
"""+'\n'.join(f"- {n}: {c:+.2f} ({'assumption' if s.startswith('A') else 'record'})" for c,n,s in j['sensitivity']['china_EF'][:7])+f"""

Assumptions carry {100*j['assumption_share_of_top_variance']['china_EF']:.0f} % of the variance explained by the top inputs. So the estimate rests more on assumptions than on records.

## Frozen first run
Tag `freeze-v1`, before any published estimate was opened: {f(fz['china_units_k'])} thousand units, {f(fz['china_EF_fp16'])} EFLOP/s, ratio {g(fz['M1'])}, single cluster {g(fz['M2'])}. The changes since then come from the review rounds and are listed in PREREG amendments 8 and 9.

## Reproduce
`python3 src/estimate.py`, `NOFACTOR=1 python3 src/estimate.py`, `python3 src/tiers.py` (from any folder), `python3 src/report.py`, `python3 src/report_tables.py`. `src/ledger_main.py` checks every quote of the main rows against the fetched pages and needs them in `extracts/` (fetch with `src/get.sh`, addresses in SOURCES-OPENED.log).
"""
open('REPORT.md','w').write(body)
