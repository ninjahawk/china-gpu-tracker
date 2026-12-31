# How many AI chips does China have?
Version 1.2, 31 December 2026

**China has about 4.7 million training-class AI chips working on the mainland (80 % interval 3.3 to 6.7 million), with about 1,900 EFLOP/s at FP16. That equals about 1.9 million NVIDIA H100s.**

**The United States has about 13 times as much AI computing power (8 to 20 times).** If each country could put everything it has on one model, that is how much faster the US would train it.
**On the largest single cluster on record in each country, the US could train the same model about 45 times faster (16 to 74 times).**

As of 31 October 2026. The estimate rests more on assumptions than on records.

## Every size
| cards on the mainland, installed and working | million cards | EFLOP/s FP16 | boards proven by hardware ID |
|---|---:|---:|---:|
| training chips | 4.7 (3.3 to 6.7) | 1,900 (1,300 to 2,790) | 149 |
| inference cards | 1.8 (1.1 to 3.2) | 150 (90 to 270) | 4 * |
| workstation cards | 2.8 (1.5 to 5.3) | 110 (50 to 220) | 1 * |
| gaming cards, desktop and laptop | 98 (61 to 158) | 2,550 (1,370 to 4,560) | 14 * |
| **all physical cards** | **108 (71 to 168)** | not added up | |

**In all, China has about 110 million GPUs and AI cards. Nine in ten are gaming cards, and a gaming card is not a training chip:** it has little memory and no fast link to other cards, so its FLOP/s do not count towards training a large model. The multiplier above uses training chips only.
\* From posts written in Chinese. They do not show where the card is.
Documented: 11.36 million PCs in internet cafes and esports hotels at the end of 2025, by their trade association. Graphics inside processors, phones and consoles are left out.

## The three counts of training chips
| | what it means | number |
|---|---|---|
| **Proven** | single boards with their own hardware ID in public records | **149** boards of China-market models; **48** of them placed in mainland China. Ascend and other Chinese chips: 0, they show no public ID |
| | units an official act shows as delivered to China | **0**: the court cases give money, or are not yet proven |
| **Documented** | statements of makers and officials, not checked by us | Huawei Ascend: over 1,000,000 shipped in 2026. T-Head: 560,000 in total by spring 2026. NVIDIA H200: about 127,000 sold to China under licence, by the US Commerce Secretary under oath. Smaller makers: see ledger |
| **Estimate** | installed and working on the mainland | **4.7 million** (3.3 to 6.7) |

Under Chinese control worldwide, with Hong Kong and data centres abroad: about 5.4 million (3.9 to 7.5). The US has about 15.0 million chips (11.5 to 19.8), and they are much faster on average.

## In days
Llama 3.1 405B took 3.8e25 operations. At 35 % utilisation (assumed) it takes about 1 day on the largest US cluster (0.9 to 3.2) and about 53 days on China's largest cluster on record (38 to 77).

## The five strongest pieces of evidence
1. **China's customs data.** Import value per unit of computer cards from Taiwan rose from 1,208 USD in 2022 to 19,590 USD in 2024: AI chips show up in ordinary trade statistics. [UN Comtrade](https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period=2024&cmdCode=847180&flowCode=M&partnerCode=490)
2. **China's ministry:** 2,592 EFLOP/s of "intelligent computing" at the end of September 2026. [gov.cn](https://www.gov.cn/lianbo/202610/content_7083833.htm)
3. **NVIDIA's filings:** 4.6 billion USD of H20 in one quarter of 2025, and 2.4 billion USD of Hopper to China in the quarter to October 2026. [10-Q of April 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm), [10-Q of October 2026](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm)
4. **Huawei:** over a million Ascend shipped in 2026. [ifeng](https://tech.ifeng.com/c/8yn7HmWsd9C) (in Chinese)
5. **The largest clusters:** 550,000 GB200 and GB300 at one US site, by its owner's statement ([Tom's Hardware](https://www.tomshardware.com/tech-industry/data-centers/elon-musks-spacexai-to-add-another-660-000-ai-gpus-this-year-nearing-a-total-of-1-44-million-in-operation-firm-is-building-1-2-gigawatt-power-plant-to-bring-systems-fully-online)); 100,000 Chinese cards in Zhengzhou ([Xinhua](https://www.news.cn/liangzi/20260727/3d82d981673c47cf8101d92399810bb3/c.html)).

## What is weakest
- **The ministry's figure is about 36 % above our middle value, and part of that gap is a matter of definition.** The ministry's research institute calls the number capacity "in use", at FP16, next to racks in use ([People's Daily Online, in Chinese](https://finance.people.com.cn/n1/2026/0912/c1004-40797500.html)). It includes inference cards. With our inference cards added, our middle value is 2,070 EFLOP/s and the gap is about 25 %. Version 1.1 explained half of the gap with an older formula that adds up six years of shipments. We no longer lean on it: the words "in use" speak against it, and no page found says how the figure is added up. If it counted only working training chips, the US lead would be about 9 times.
- **The width of the interval is a judgement.** It comes mostly from an error margin we set by hand. Without it the interval for the US lead would be 10 to 16.
- **Diverted NVIDIA chips:** we estimate about 290,000 (130,000 to 590,000). How much of the unexplained import value is AI hardware is an assumption. For 2026 we now use China's own monthly customs figures. That was a departure from our rule fixed beforehand, made after seeing the data: the figures do not split our codes by country, so we assume the share of the four countries. The result means that hardware outside licences came in more than twice as fast in 2026 as in 2023 to 2025. No record shows that directly; it follows from high imports while licensed sales were small. Memory prices also rose in 2026. If that makes the AI share 40 % smaller, the US lead is 13.3 instead of 12.8.
- **China may have a larger cluster that nobody has published.** With one, the single-cluster lead would be about 24 times.
- **Gaming cards** rest on world shipments times an assumed Chinese share. Two other routes give more: about 135 and 163 million instead of 98. A mix of all three gives 129 million.
- **Not corrected:** software, network and actual use. Rough corrections are in REPORT.md; they raise the US lead.

## Against published estimates
Opened only after our first number was frozen. Epoch AI's shares (72 % US, about 10 % China) make the US lead about 7 times, below our interval. The reasons are in methods/11-published-estimates.md. After that comparison, review fixes moved our number from 11.7 to 13, further away from theirs; both versions are kept.

## Changes since the last version
China's count of training chips went from 4.6 to 4.7 million, and the US lead from 14 to 13 times. The reason is China's customs data for January to October 2026, which replaced an assumption: about 8 billion USD of AI hardware bought outside licences in 2026 instead of about 2.4 billion. With the old assumption the lead would be 13.6 times instead of 12.8. The number of licensed H200 is now a statement under oath (about 127,000) instead of money divided by a price. All earlier headlines are in CHANGELOG.md.
