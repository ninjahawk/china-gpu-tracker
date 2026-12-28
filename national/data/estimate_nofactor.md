| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 4,144 / 4,630 / 5,192 |
| china_EF_fp16 | 1,515 / 1,784 / 2,139 |
| china_H100e_k | 1,531 / 1,803 / 2,162 |
| china_H100e_geo_k | 2,187 / 2,500 / 2,891 |
| china_H100e_mem_k | 3,555 / 3,966 / 4,449 |
| hk_units_k | 30 / 48 / 66 |
| abroad_units_k | 90 / 222 / 552 |
| controlled_units_k | 4,754 / 5,280 / 5,923 |
| controlled_EF | 2,004 / 2,432 / 3,151 |
| us_units_k | 12,892 / 14,947 / 17,611 |
| us_EF_fp16 | 21,204 / 24,265 / 28,162 |
| us_H100e_k | 21,429 / 24,523 / 28,461 |
| us_controlled_EF | 26,807 / 30,342 / 35,067 |
| M1 | 10.90 / 13.60 / 16.91 |
| M1_controlled | 9.40 / 12.47 / 15.84 |
| M1_memory | 5.26 / 6.20 / 7.33 |
| M1_geo | 7.61 / 9.18 / 11.07 |
| M2 | 15.63 / 44 / 74 |
| M2_if_unrecorded_larger_cluster | 7.76 / 24 / 53 |
| customs_excess_2023_25_BUSD | 51 / 51 / 51 |
| diverted_BUSD | 8.63 / 14.59 / 22 |
| DeepSeek_V3_days_us | 0.08 / 0.10 / 0.29 |
| DeepSeek_V3_days_cn | 3.49 / 4.86 / 7.01 |
| cluster_us_EF | 390 / 1,126 / 1,475 |
| cluster_cn_EF | 16.40 / 24 / 33 |
| us_nvidia_EF | 14,466 / 16,277 / 18,199 |
| us_custom_EF | 5,614 / 7,845 / 11,281 |
| domestic_units_k | 2,365 / 2,747 / 3,209 |
| domestic_share_EF | 0.50 / 0.59 / 0.66 |
| days_llama_all_us | 0.04 / 0.05 / 0.06 |
| days_llama_all_cn | 0.59 / 0.70 / 0.83 |
| days_llama_one_us | 0.85 / 1.12 / 3.22 |
| days_llama_one_cn | 38 / 53 / 77 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 159 / 203 / 258 | 49 / 63 / 80 |
| A800 (FY24) | 90 / 125 / 169 | 28 / 39 / 53 |
| H800, H100 legal (FY24) | 71 / 89 / 111 | 70 / 88 / 110 |
| H20 | 993 / 1,134 / 1,296 | 147 / 168 / 192 |
| H200 licensed | 18.36 / 33 / 51 | 18.16 / 32 / 51 |
| AMD MI308 | 31 / 36 / 42 | 8.17 / 13.64 / 22 |
| NVIDIA, not sold under licence | 114 / 222 / 410 | 153 / 307 / 585 |
| Ascend to 2024 | 147 / 241 / 394 | 51 / 83 / 137 |
| Ascend 2025 | 141 / 269 / 510 | 68 / 132 / 256 |
| Ascend 2026 to Oct | 474 / 603 / 720 | 258 / 337 / 426 |
| T-Head Zhenwu | 552 / 628 / 771 | 78 / 128 / 212 |
| Cambricon cloud | 243 / 285 / 335 | 93 / 130 / 182 |
| Kunlunxin P800 | 78 / 138 / 245 | 27 / 48 / 84 |
| Hygon DCU | 130 / 239 / 438 | 40 / 77 / 149 |
| MetaX, Moore Threads, Biren, Iluvatar | 151 / 237 / 374 | 32 / 56 / 97 |

**china_units**: share of China-booked and Chinese-made chips inside the mainland +0.37 [A]; T1 packages per stated Ascend unit +0.37 [A]; Ascend 2025, k +0.33 [A]; retirement per year -0.31 [A]; Hygon DCU T1, k +0.29 [A]; four smaller makers, k +0.21 [R]; Zhenwu May-Oct 2026, k +0.20 [A]
**china_EF**: diverted price per GPU with server, k$ -0.43 [R]; AI share of the unexplained customs excess +0.37 [A]; T1 packages per stated Ascend unit +0.32 [A]; Ascend 2025, k +0.28 [A]; share of China-booked and Chinese-made chips inside the mainland +0.24 [A]; diverted hardware Jan-Oct 2026, B$ +0.22 [A]; mean FP16 PF Zhenwu +0.20 [A]
**M1**: Broadcom revenue per TPU, k$ -0.41 [A]; diverted price per GPU with server, k$ +0.34 [R]; AI share of the unexplained customs excess -0.29 [A]; share of NVIDIA ex-China units inside the US +0.29 [A]; T1 packages per stated Ascend unit -0.25 [A]; Ascend 2025, k -0.22 [A]; mean BF16 PF per TPU +0.22 [A]
**M2**: FP16 PF per card, Sugon 8000 -0.38 [A]; share usable as one run (CN) -0.34 [A]; share of Colossus 2 usable as one run +0.34 [A]; GB300 third block running by 31 Oct +0.11 [R]; share of last quarter installed -0.00 [A]; share of licensed H200 inside mainland +0.00 [A]; four smaller makers, k +0.00 [R]

{'china_units': 0.85, 'china_EF': 0.76, 'M1': 0.85, 'M2': 0.97}