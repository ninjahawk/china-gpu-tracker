# 02 Trade records
**Sources.** UN Comtrade public preview (`src/trade.py`, `data/trade.csv`): China's own import declarations by origin, HS 8471.50, 8471.80, 8473.30, 8542.31, 2020 to 2025; exports of Hong Kong, Singapore, Malaysia and the US to China, Taiwan to China up to 2024. Reachable detail: HS6, yearly. China's query site for eight-digit codes and provinces refused (HTTP 412); the US Census API needs a key. Since 31 December 2026 also China's monthly bulletin (see below).
**Idea.** Unit value is a fingerprint. An ordinary card is worth a few hundred dollars, an AI accelerator over ten thousand.
**Result.** China's imports under 8471.80 with origin Taiwan:

| year | million USD | thousand units | USD per unit |
|---|---:|---:|---:|
| 2020 | 1,320 | 1,612 | 819 |
| 2021 | 1,680 | 1,794 | 935 |
| 2022 | 1,640 | 1,357 | 1,208 |
| 2023 | 6,820 | 1,007 | 6,770 |
| 2024 | 15,600 | 796 | 19,590 |
| 2025 | 11,440 | 913 | 12,530 |

Servers (8471.50) of origin Taiwan: 4.75 B USD in 2024 and 10.66 B in 2025, against about 0.7 B in 2022. Of origin Malaysia: 2.41 B in 2025 at 76,029 USD per unit. Origin Mexico, 8471.80: 1.86 B in 2025 at 47,750 USD per unit.
Goods barred by US rules are not barred by Chinese customs law, so an importer has little reason to hide them from Chinese customs. Growth over the 2020-2022 level from these origins is about 50 B USD for 2023 to 2025. NVIDIA's own China data-centre sales in that time come to about 24 B. The rest is general servers, networking, gaming cards and hardware sold outside licences, in unknown shares.

**2026, added 31 December 2026.** China's customs office publishes a monthly bulletin, reachable without a login ([index](http://english.customs.gov.cn/statics/report/monthly.html)). `src/gacc_monthly.py` reads tables 14 and 16 for every month of 2025 and 2026 into `data/gacc_monthly.csv`. The newest month is November 2026, published 21 December.
The line "central processing units" is HS 8471.50 and "parts and accessories" is HS 8473.30: both equal Comtrade's yearly values within 1 % in 2022 to 2025. HS 8471.80 is not named; it is most of what is left of the total (the rest was 1.2 to 1.8 B USD a year).

| billion USD, all origins | 2024 | 2025 | Jan-Oct 2025 | Jan-Oct 2026 |
|---|---:|---:|---:|---:|
| 8471.50 | 11.8 | 21.9 | 19.2 | 17.4 |
| rest line, mostly 8471.80 | 24.0 | 21.4 | 18.7 | 24.4 |
| 8473.30 parts, not used | 22.9 | 28.6 | 21.0 | 93.3 |

So the flow of 2026 did not fall after the 2025 rules. With 40 to 70 % from the four origins (it was 65 % in 2025 and 69 % in 2024; assumed for 2026) about 20 B USD lie above the old level, and with the same assumed AI share about 8 B USD (4 to 13) are AI hardware outside licences. Version 1.1 had assumed 0.8 to 7 B USD.
**What this rests on.** Amendment 12 asked for the same origins and codes. The bulletin has the codes but not their origins, so using it is a departure from the rule fixed beforehand, decided after the direction was known (amendments 13 and 15). The result means about 8 B USD in ten months against about 4 B a year in 2023 to 2025. That is not observed. It follows from high imports, small licensed sales and an unchanged AI share. With 0.6 times that share it is about 5 B, and the US lead 13.3 instead of 12.8 (`data/estimate_lowai2026.json`). Inference and workstation cards that need no licence are not taken off, so a part of the 8 B may be such cards.
**Origins.** Table 16 gives origins for all of HS chapter 84 only. January to October 2026 against 2025: Vietnam 54.5 against 17.1 B USD; Taiwan 32.8 against 30.5; Malaysia 11.8 against 9.4; United States 15.6 against 15.0. That is why the share of the four is set lower than in 2025.
**Check by mirror data.** Hong Kong's exports to China under both codes: 15.7 B USD in 2024, 20.8 B in 2025, 15.5 B in January to September 2026, which is 14 % less than in the same months of 2025. The fall is one month: March 2025 alone had 6.2 B, before the H20 rule of April. Without March, Hong Kong rose by 20 %. China's own figures for January to September are level (35.5 and 35.6 B); October 2026 makes the growth. The two records do not contradict each other, and neither shows how much is AI hardware.
**Parts, HS 8473.30.** Value rose 4.4 times while weight fell by 7 % (January to November). Storage units (8471.70) show the same pattern: value 2.6 times, units down 9 %. That fits higher memory prices, but bare AI boards can also be declared here. We do not count any of it, so this is a possible gap.
**Not reached.** Eight-digit codes, provinces by code, origins by code for 2026. Taiwan's customs and trade sites did not answer or refused, and Comtrade has no monthly Taiwan data.

**Cannot see.** What is inside a code. Epoch AI has published an analysis of customs records too; it was opened only after our freeze.
