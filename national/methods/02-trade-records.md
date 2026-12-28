# 02 Trade records
**Sources.** UN Comtrade public preview (`src/trade.py`, `data/trade.csv`): China's own import declarations by origin, HS 8471.50, 8471.80, 8473.30, 8542.31, 2020 to 2025; exports of Hong Kong, Singapore, Malaysia and the US to China, Taiwan to China up to 2024. Reachable detail: HS6, yearly. Monthly data for 2025 and 2026 returned nothing; China's own statistics site refused (HTTP 412); the US Census API needs a key.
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
**Cannot see.** What is inside a code. 2026. Epoch AI has published an analysis of customs records too; it was opened only after our freeze.
