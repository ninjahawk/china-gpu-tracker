# How many AI chips does China have?
Version 1, 28 December 2026

**China has about 4.6 million training-class AI chips working on the mainland (80 % interval 3.3 to 6.6 million), with about 1,800 EFLOP/s at FP16. That equals about 1.8 million NVIDIA H100s.**

**The United States has about 14 times as much AI computing power (9 to 21 times).** If each country could put everything it has on one model, that is how much faster the US would train it.
**On the largest single cluster on record in each country, the US could train the same model about 44 times faster (16 to 74 times).**

As of 31 October 2026. The estimate rests more on assumptions than on records.

## The three counts
| | what it means | number |
|---|---|---|
| **Proven** | single boards with their own hardware ID in public records | **149** boards of China-market models; **48** of them placed in mainland China. Ascend and other Chinese chips: 0, they show no public ID |
| | units an official act shows as delivered to China | **0**: the court cases give money, or are not yet proven |
| **Documented** | makers' own statements, not checked by us | Huawei Ascend: over 1,000,000 shipped in 2026. T-Head: 560,000 in total by spring 2026. Smaller makers: see ledger |
| **Estimate** | installed and working on the mainland | **4.6 million** (3.3 to 6.6) |

Under Chinese control worldwide, with Hong Kong and data centres abroad: about 5.3 million (3.8 to 7.4). The US has about 15.0 million chips (11.5 to 19.8), and they are much faster on average.
Inference, workstation and gaming cards are not in these numbers. There is no estimate for them yet.

## In days
Llama 3.1 405B took 3.8e25 operations. At 35 % utilisation (assumed) it takes about 1 day on the largest US cluster (0.9 to 3.2) and about 53 days on China's largest cluster on record (38 to 77).

## The five strongest pieces of evidence
1. **China's customs data.** Import value per unit of computer cards from Taiwan rose from 1,208 USD in 2022 to 19,590 USD in 2024: AI chips show up in ordinary trade statistics. [UN Comtrade](https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period=2024&cmdCode=847180&flowCode=M&partnerCode=490)
2. **China's ministry:** 2,592 EFLOP/s of "intelligent computing" at the end of September 2026. [gov.cn](https://www.gov.cn/lianbo/202610/content_7083833.htm)
3. **NVIDIA's filings:** 4.6 billion USD of H20 in one quarter of 2025, and 2.4 billion USD of Hopper to China in the quarter to October 2026. [10-Q of April 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm), [10-Q of October 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)
4. **Huawei:** over a million Ascend shipped in 2026. [ifeng](https://tech.ifeng.com/c/8yn7HmWsd9C) (in Chinese)
5. **The largest clusters:** 550,000 GB200 and GB300 at one US site, by its owner's statement ([Tom's Hardware](https://www.tomshardware.com/tech-industry/data-centers/elon-musks-spacexai-to-add-another-660-000-ai-gpus-this-year-nearing-a-total-of-1-44-million-in-operation-firm-is-building-1-2-gigawatt-power-plant-to-bring-systems-fully-online)); 100,000 Chinese cards in Zhengzhou ([Xinhua](https://www.news.cn/liangzi/20260727/3d82d981673c47cf8101d92399810bb3/c.html)).

## What is weakest
- **The ministry's figure is about 44 % above our middle value**, near the top of our interval. If it counts only training-class chips, the US lead is about 9 times, not 14. Its scope is not published in detail.
- **The width of the interval is a judgement.** It comes mostly from an error margin we set by hand. Without it the interval for the US lead would be 11 to 17.
- **Diverted NVIDIA chips:** we estimate about 220,000 (110,000 to 450,000). How much of the unexplained import value is AI hardware is an assumption, and 2026 has no customs data yet.
- **China may have a larger cluster that nobody has published.** With one, the single-cluster lead would be about 24 times.
- **Not corrected:** software, network and actual use. Rough corrections are in REPORT.md; they raise the US lead.

## Against published estimates
Opened only after our first number was frozen. Epoch AI's shares (72 % US, about 10 % China) make the US lead about 7 times, below our interval. The reasons are in methods/11-published-estimates.md. After that comparison, review fixes moved our number from 11.7 to 14, further away from theirs; both versions are kept.

## Changes since the last version
First version. The frozen first run is in CHANGELOG.md.
