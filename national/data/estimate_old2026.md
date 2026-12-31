| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 3,278 / 4,639 / 6,573 |
| china_EF_fp16 | 1,241 / 1,799 / 2,612 |
| china_H100e_k | 1,255 / 1,818 / 2,640 |
| china_H100e_geo_k | 1,759 / 2,515 / 3,598 |
| china_H100e_mem_k | 2,810 / 3,981 / 5,639 |
| hk_units_k | 37 / 58 / 78 |
| abroad_units_k | 90 / 223 / 550 |
| controlled_units_k | 3,839 / 5,317 / 7,390 |
| controlled_EF | 1,776 / 2,501 / 3,572 |
| us_units_k | 11,460 / 14,997 / 19,760 |
| us_EF_fp16 | 18,729 / 24,338 / 31,804 |
| us_H100e_k | 18,928 / 24,596 / 32,141 |
| us_controlled_EF | 23,560 / 30,488 / 39,716 |
| M1 | 8.60 / 13.56 / 21 |
| M1_controlled | 7.86 / 12.20 / 18.76 |
| M1_memory | 4.03 / 6.20 / 9.53 |
| M1_geo | 5.90 / 9.17 / 14.19 |
| M2 | 15.69 / 45 / 74 |
| M2_if_unrecorded_larger_cluster | 7.78 / 24 / 53 |
| customs_excess_2023_25_BUSD | 51 / 51 / 51 |
| diverted_BUSD | 8.61 / 14.58 / 22 |
| diverted_2026_BUSD | 0.80 / 2.37 / 6.98 |
| imports_2026_four_origins_BUSD | 18.95 / 22 / 26 |
| imports_2026_excess_BUSD | 16.71 / 20 / 23 |
| DeepSeek_V3_days_us | 0.08 / 0.10 / 0.29 |
| DeepSeek_V3_days_cn | 3.50 / 4.86 / 7.00 |
| cluster_us_EF | 391 / 1,129 / 1,478 |
| cluster_cn_EF | 16.41 / 24 / 33 |
| us_nvidia_EF | 12,660 / 16,255 / 20,870 |
| us_custom_EF | 5,259 / 7,873 / 12,009 |
| domestic_units_k | 1,917 / 2,749 / 3,956 |
| domestic_share_EF | 0.50 / 0.59 / 0.66 |
| days_llama_all_us | 0.04 / 0.05 / 0.07 |
| days_llama_all_cn | 0.48 / 0.70 / 1.01 |
| days_llama_one_us | 0.85 / 1.11 / 3.21 |
| days_llama_one_cn | 38 / 53 / 77 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 135 / 203 / 305 | 42 / 63 / 95 |
| A800 (FY24) | 79 / 125 / 195 | 25 / 39 / 61 |
| H800, H100 legal (FY24) | 59 / 89 / 132 | 59 / 88 / 131 |
| H20 | 796 / 1,135 / 1,615 | 118 / 168 / 239 |
| H200 licensed | 20 / 39 / 69 | 20 / 39 / 68 |
| AMD MI308 | 25 / 36 / 52 | 7.45 / 13.63 / 25 |
| NVIDIA, not sold under licence | 104 / 219 / 444 | 141 / 303 / 631 |
| Ascend to 2024 | 133 / 241 / 435 | 46 / 83 / 151 |
| Ascend 2025 | 131 / 269 / 552 | 63 / 133 / 277 |
| Ascend 2026 to Oct | 401 / 595 / 872 | 220 / 335 / 504 |
| T-Head Zhenwu | 444 / 639 / 935 | 71 / 128 / 234 |
| Cambricon cloud | 198 / 285 / 410 | 81 / 130 / 207 |
| Kunlunxin P800 | 72 / 138 / 267 | 25 / 48 / 92 |
| Hygon DCU | 120 / 238 / 472 | 37 / 77 / 160 |
| MetaX, Moore Threads, Biren, Iluvatar | 136 / 238 / 416 | 29 / 56 / 106 |

**china_units**: China model error (missed channels, bias) +0.94 [A]; T1 packages per stated Ascend unit +0.12 [A]; share of China-booked and Chinese-made chips inside the mainland +0.11 [A]; Ascend 2025, k +0.11 [A]; retirement per year -0.10 [A]; Hygon DCU T1, k +0.09 [A]; H20 price to NVIDIA, k$ -0.07 [R]
**china_EF**: China model error (missed channels, bias) +0.87 [A]; diverted price per GPU with server, k$ -0.20 [R]; AI share of the unexplained customs excess +0.17 [A]; T1 packages per stated Ascend unit +0.14 [A]; Ascend 2025, k +0.13 [A]; diverted hardware Jan-Oct 2026, B$ +0.11 [A]; share of China-booked and Chinese-made chips inside the mainland +0.10 [A]
**M1**: China model error (missed channels, bias) -0.71 [A]; US model error +0.47 [A]; Broadcom revenue per TPU, k$ -0.20 [A]; diverted price per GPU with server, k$ +0.17 [R]; AI share of the unexplained customs excess -0.14 [A]; share of NVIDIA ex-China units inside the US +0.14 [A]; T1 packages per stated Ascend unit -0.12 [A]
**M2**: FP16 PF per card, Sugon 8000 -0.38 [A]; share of Colossus 2 usable as one run +0.34 [A]; share usable as one run (CN) -0.34 [A]; GB300 third block running by 31 Oct +0.12 [R]; share of Google and AWS chips in the US +0.01 [R]; mean FP16 PF DCU -0.00 [A]; Hopper units, stated 4 M, scope -0.00 [R]

{'china_units': 0.99, 'china_EF': 0.96, 'M1': 0.97, 'M2': 0.96}