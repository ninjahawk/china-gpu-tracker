#!/usr/bin/env python3
"""Writes ANSWER.md and the national block of the top README from data/estimate.json, so no number is typed by hand."""
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
j=json.load(open('data/estimate.json')); nf=json.load(open('data/estimate_nofactor.json'))
M=lambda k: [f'{x/1000:.1f}' for x in j[k]]
def g(v): return [f'{x:,.0f}' for x in (round(y,-1 if y<1000 else -2) if y>=100 else y for y in v)]
u,h,ef,us=M('china_units_k'),M('china_H100e_k'),g(j['china_EF_fp16']),g(j['us_EF_fp16']); m1,m2=g(j['M1']),g(j['M2']); cw,ub=M('controlled_units_k'),M('us_units_k')
dU,dC=j['days_llama_one_us'],j['days_llama_one_cn']; mi=2592
BLOCK=f"""**China has about {u[1]} million training-class AI chips working on the mainland (80 % interval {u[0]} to {u[2]} million), with about {ef[1]} EFLOP/s at FP16. That equals about {h[1]} million NVIDIA H100s.**

**The United States has about {m1[1]} times as much AI computing power ({m1[0]} to {m1[2]} times).** If each country could put everything it has on one model, that is how much faster the US would train it.
**On the largest single cluster on record in each country, the US could train the same model about {m2[1]} times faster ({m2[0]} to {m2[2]} times).**

As of 31 October 2026. The estimate rests more on assumptions than on records."""
A=f"""# How many AI chips does China have?
Version 1, 28 December 2026

{BLOCK}

## The three counts
| | what it means | number |
|---|---|---|
| **Proven** | single boards with their own hardware ID in public records | **149** boards of China-market models; **48** of them placed in mainland China. Ascend and other Chinese chips: 0, they show no public ID |
| | units an official act shows as delivered to China | **0**: the court cases give money, or are not yet proven |
| **Documented** | makers' own statements, not checked by us | Huawei Ascend: over 1,000,000 shipped in 2026. T-Head: 560,000 in total by spring 2026. Smaller makers: see ledger |
| **Estimate** | installed and working on the mainland | **{u[1]} million** ({u[0]} to {u[2]}) |

Under Chinese control worldwide, with Hong Kong and data centres abroad: about {cw[1]} million ({cw[0]} to {cw[2]}). The US has about {ub[1]} million chips ({ub[0]} to {ub[2]}), and they are much faster on average.
Inference, workstation and gaming cards are not in these numbers. There is no estimate for them yet.

## In days
Llama 3.1 405B took 3.8e25 operations. At 35 % utilisation (assumed) it takes about {dU[1]:.0f} day on the largest US cluster ({dU[0]:.1f} to {dU[2]:.1f}) and about {dC[1]:.0f} days on China's largest cluster on record ({dC[0]:.0f} to {dC[2]:.0f}).

## The five strongest pieces of evidence
1. **China's customs data.** Import value per unit of computer cards from Taiwan rose from 1,208 USD in 2022 to 19,590 USD in 2024: AI chips show up in ordinary trade statistics. [UN Comtrade](https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period=2024&cmdCode=847180&flowCode=M&partnerCode=490)
2. **China's ministry:** 2,592 EFLOP/s of "intelligent computing" at the end of September 2026. [gov.cn](https://www.gov.cn/lianbo/202610/content_7083833.htm)
3. **NVIDIA's filings:** 4.6 billion USD of H20 in one quarter of 2025, and 2.4 billion USD of Hopper to China in the quarter to October 2026. [10-Q of April 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm), [10-Q of October 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)
4. **Huawei:** over a million Ascend shipped in 2026. [ifeng](https://tech.ifeng.com/c/8yn7HmWsd9C) (in Chinese)
5. **The largest clusters:** 550,000 GB200 and GB300 at one US site, by its owner's statement ([Tom's Hardware](https://www.tomshardware.com/tech-industry/data-centers/elon-musks-spacexai-to-add-another-660-000-ai-gpus-this-year-nearing-a-total-of-1-44-million-in-operation-firm-is-building-1-2-gigawatt-power-plant-to-bring-systems-fully-online)); 100,000 Chinese cards in Zhengzhou ([Xinhua](https://www.news.cn/liangzi/20260727/3d82d981673c47cf8101d92399810bb3/c.html)).

## What is weakest
- **The ministry's figure is about {100*(mi/j['china_EF_fp16'][1]-1):.0f} % above our middle value**, near the top of our interval. If it counts only training-class chips, the US lead is about {j['us_EF_fp16'][1]/mi:.0f} times, not {m1[1]}. Its scope is not published in detail.
- **The width of the interval is a judgement.** It comes mostly from an error margin we set by hand. Without it the interval for the US lead would be {nf['M1'][0]:.0f} to {nf['M1'][2]:.0f}.
- **Diverted NVIDIA chips:** we estimate about {round(j['by_chip']['NVIDIA, not sold under licence']['units_k'][1],-1):.0f},000 ({round(j['by_chip']['NVIDIA, not sold under licence']['units_k'][0],-1):.0f},000 to {round(j['by_chip']['NVIDIA, not sold under licence']['units_k'][2],-1):.0f},000). How much of the unexplained import value is AI hardware is an assumption, and 2026 has no customs data yet.
- **China may have a larger cluster that nobody has published.** With one, the single-cluster lead would be about {j['M2_if_unrecorded_larger_cluster'][1]:.0f} times.
- **Not corrected:** software, network and actual use. Rough corrections are in REPORT.md; they raise the US lead.

## Against published estimates
Opened only after our first number was frozen. Epoch AI's shares (72 % US, about 10 % China) make the US lead about 7 times, below our interval. The reasons are in methods/11-published-estimates.md. After that comparison, review fixes moved our number from 11.7 to {m1[1]}, further away from theirs; both versions are kept.

## Changes since the last version
First version. The frozen first run is in CHANGELOG.md.
"""
open('ANSWER.md','w').write(A)
R=open('../README.md').read()
sec=f"""<!-- national:start -->
## How many AI chips does China have?

{BLOCK}

Last updated: 28 December 2026 (version 1). **[The answer on one page](national/ANSWER.md)** · **[Report](national/REPORT.md)** · **[Ledger, 254 rows](national/LEDGER.csv)** · **[Review log](national/review/REVIEW-LOG.md)** · **[Changes](national/CHANGELOG.md)**

The count combines customs data, company filings, tenders, court files, official figures and board IDs. The board-ID census below was the first of these methods. It proves single boards and says nothing about the national stock.

---
<!-- national:end -->

"""
R=re.sub(r'<!-- national:start -->.*?<!-- national:end -->\n\n','',R,flags=re.S)
i=R.index('## Headline'); open('../README.md','w').write(R[:i]+sec+R[i:])
n=sum(1 for _ in __import__('csv').DictReader(open('LEDGER.csv'))); assert n==254,('ledger rows in README',n)
