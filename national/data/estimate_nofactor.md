| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 4,210 / 4,712 / 5,296 |
| china_EF_fp16 | 1,578 / 1,891 / 2,321 |
| china_H100e_k | 1,595 / 1,911 / 2,346 |
| china_H100e_geo_k | 2,260 / 2,616 / 3,085 |
| china_H100e_mem_k | 3,642 / 4,095 / 4,651 |
| hk_units_k | 37 / 58 / 78 |
| abroad_units_k | 90 / 222 / 551 |
| controlled_units_k | 4,835 / 5,379 / 6,041 |
| controlled_EF | 2,093 / 2,567 / 3,328 |
| us_units_k | 12,909 / 14,949 / 17,605 |
| us_EF_fp16 | 21,221 / 24,270 / 28,144 |
| us_H100e_k | 21,446 / 24,527 / 28,443 |
| us_controlled_EF | 26,826 / 30,341 / 35,046 |
| M1 | 10.09 / 12.84 / 16.17 |
| M1_controlled | 8.90 / 11.83 / 15.15 |
| M1_memory | 5.05 / 6.01 / 7.14 |
| M1_geo | 7.18 / 8.78 / 10.68 |
| M2 | 15.65 / 45 / 74 |
| M2_if_unrecorded_larger_cluster | 7.81 / 24 / 53 |
| customs_excess_2023_25_BUSD | 51 / 51 / 51 |
| diverted_BUSD | 10.54 / 19.46 / 30 |
| diverted_2026_BUSD | 4.23 / 7.95 / 12.57 |
| imports_2026_four_origins_BUSD | 18.95 / 22 / 26 |
| imports_2026_excess_BUSD | 16.71 / 20 / 23 |
| DeepSeek_V3_days_us | 0.08 / 0.10 / 0.29 |
| DeepSeek_V3_days_cn | 3.50 / 4.86 / 7.01 |
| cluster_us_EF | 391 / 1,127 / 1,476 |
| cluster_cn_EF | 16.41 / 24 / 33 |
| us_nvidia_EF | 14,475 / 16,287 / 18,199 |
| us_custom_EF | 5,631 / 7,849 / 11,270 |
| domestic_units_k | 2,365 / 2,745 / 3,207 |
| domestic_share_EF | 0.46 / 0.56 / 0.64 |
| days_llama_all_us | 0.04 / 0.05 / 0.06 |
| days_llama_all_cn | 0.54 / 0.66 / 0.80 |
| days_llama_one_us | 0.85 / 1.12 / 3.21 |
| days_llama_one_cn | 38 / 53 / 77 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 159 / 203 / 258 | 50 / 63 / 80 |
| A800 (FY24) | 90 / 125 / 169 | 28 / 39 / 53 |
| H800, H100 legal (FY24) | 71 / 89 / 111 | 70 / 88 / 110 |
| H20 | 993 / 1,134 / 1,296 | 147 / 168 / 192 |
| H200 licensed | 22 / 39 / 62 | 22 / 39 / 61 |
| AMD MI308 | 31 / 36 / 42 | 8.17 / 13.63 / 22 |
| NVIDIA, not sold under licence | 141 / 294 / 546 | 191 / 406 / 779 |
| Ascend to 2024 | 147 / 241 / 395 | 50 / 83 / 137 |
| Ascend 2025 | 142 / 269 / 509 | 69 / 132 / 255 |
| Ascend 2026 to Oct | 473 / 602 / 720 | 257 / 337 / 425 |
| T-Head Zhenwu | 551 / 628 / 770 | 78 / 128 / 213 |
| Cambricon cloud | 243 / 285 / 335 | 93 / 130 / 182 |
| Kunlunxin P800 | 78 / 139 / 245 | 27 / 48 / 85 |
| Hygon DCU | 130 / 239 / 437 | 40 / 77 / 149 |
| MetaX, Moore Threads, Biren, Iluvatar | 151 / 237 / 373 | 32 / 56 / 96 |

**china_units**: share of China-booked and Chinese-made chips inside the mainland +0.37 [A]; T1 packages per stated Ascend unit +0.35 [A]; Ascend 2025, k +0.31 [A]; retirement per year -0.30 [A]; Hygon DCU T1, k +0.28 [A]; AI share of the unexplained customs excess +0.26 [A]; diverted price per GPU with server, k$ -0.24 [R]
**china_EF**: AI share of the unexplained customs excess +0.54 [A]; diverted price per GPU with server, k$ -0.47 [R]; T1 packages per stated Ascend unit +0.26 [A]; Ascend 2025, k +0.23 [A]; share of China-booked and Chinese-made chips inside the mainland +0.21 [A]; their mean FP16 PF +0.21 [A]; mean FP16 PF Zhenwu +0.17 [A]
**M1**: AI share of the unexplained customs excess -0.44 [A]; diverted price per GPU with server, k$ +0.39 [R]; Broadcom revenue per TPU, k$ -0.38 [A]; share of NVIDIA ex-China units inside the US +0.27 [A]; T1 packages per stated Ascend unit -0.22 [A]; mean BF16 PF per TPU +0.20 [A]; Ascend 2025, k -0.19 [A]
**M2**: FP16 PF per card, Sugon 8000 -0.38 [A]; share usable as one run (CN) -0.34 [A]; share of Colossus 2 usable as one run +0.34 [A]; GB300 third block running by 31 Oct +0.12 [R]; mean FP16 PF DCU -0.01 [A]; AI share of the unexplained customs excess -0.01 [A]; H20 share of China data-centre revenue FY25 +0.01 [A]

{'china_units': 0.83, 'china_EF': 0.73, 'M1': 0.81, 'M2': 0.97}