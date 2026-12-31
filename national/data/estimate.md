| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 3,328 / 4,718 / 6,684 |
| china_EF_fp16 | 1,302 / 1,902 / 2,792 |
| china_H100e_k | 1,315 / 1,922 / 2,822 |
| china_H100e_geo_k | 1,828 / 2,629 / 3,791 |
| china_H100e_mem_k | 2,890 / 4,104 / 5,836 |
| hk_units_k | 37 / 58 / 78 |
| abroad_units_k | 90 / 222 / 551 |
| controlled_units_k | 3,893 / 5,400 / 7,509 |
| controlled_EF | 1,847 / 2,616 / 3,754 |
| us_units_k | 11,455 / 15,005 / 19,755 |
| us_EF_fp16 | 18,723 / 24,360 / 31,802 |
| us_H100e_k | 18,922 / 24,618 / 32,139 |
| us_controlled_EF | 23,522 / 30,492 / 39,689 |
| M1 | 8.05 / 12.82 / 20 |
| M1_controlled | 7.47 / 11.65 / 18.02 |
| M1_memory | 3.89 / 6.01 / 9.27 |
| M1_geo | 5.62 / 8.77 / 13.68 |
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
| us_nvidia_EF | 12,656 / 16,266 / 20,875 |
| us_custom_EF | 5,255 / 7,875 / 11,998 |
| domestic_units_k | 1,915 / 2,751 / 3,954 |
| domestic_share_EF | 0.46 / 0.56 / 0.64 |
| days_llama_all_us | 0.04 / 0.05 / 0.07 |
| days_llama_all_cn | 0.45 / 0.66 / 0.97 |
| days_llama_one_us | 0.85 / 1.12 / 3.21 |
| days_llama_one_cn | 38 / 53 / 77 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 135 / 203 / 305 | 42 / 63 / 95 |
| A800 (FY24) | 79 / 125 / 195 | 25 / 39 / 61 |
| H800, H100 legal (FY24) | 60 / 89 / 132 | 59 / 88 / 131 |
| H20 | 796 / 1,133 / 1,616 | 118 / 168 / 239 |
| H200 licensed | 20 / 39 / 68 | 20 / 39 / 68 |
| AMD MI308 | 25 / 36 / 52 | 7.44 / 13.63 / 25 |
| NVIDIA, not sold under licence | 132 / 292 / 593 | 178 / 404 / 842 |
| Ascend to 2024 | 133 / 240 / 437 | 46 / 83 / 152 |
| Ascend 2025 | 131 / 268 / 551 | 63 / 132 / 276 |
| Ascend 2026 to Oct | 401 / 594 / 870 | 220 / 335 / 503 |
| T-Head Zhenwu | 444 / 639 / 935 | 71 / 128 / 235 |
| Cambricon cloud | 198 / 285 / 411 | 81 / 130 / 207 |
| Kunlunxin P800 | 72 / 138 / 268 | 25 / 48 / 93 |
| Hygon DCU | 120 / 239 / 475 | 37 / 77 / 161 |
| MetaX, Moore Threads, Biren, Iluvatar | 135 / 237 / 415 | 29 / 56 / 106 |

**china_units**: China model error (missed channels, bias) +0.94 [A]; share of China-booked and Chinese-made chips inside the mainland +0.12 [A]; T1 packages per stated Ascend unit +0.11 [A]; Ascend 2025, k +0.10 [A]; retirement per year -0.10 [A]; Hygon DCU T1, k +0.09 [A]; AI share of the unexplained customs excess +0.08 [A]
**china_EF**: China model error (missed channels, bias) +0.85 [A]; AI share of the unexplained customs excess +0.27 [A]; diverted price per GPU with server, k$ -0.24 [R]; T1 packages per stated Ascend unit +0.13 [A]; Ascend 2025, k +0.12 [A]; share of China-booked and Chinese-made chips inside the mainland +0.11 [A]; their mean FP16 PF +0.11 [A]
**M1**: China model error (missed channels, bias) -0.69 [A]; US model error +0.47 [A]; AI share of the unexplained customs excess -0.22 [A]; diverted price per GPU with server, k$ +0.20 [R]; Broadcom revenue per TPU, k$ -0.20 [A]; share of NVIDIA ex-China units inside the US +0.14 [A]; T1 packages per stated Ascend unit -0.11 [A]
**M2**: FP16 PF per card, Sugon 8000 -0.38 [A]; share usable as one run (CN) -0.34 [A]; share of Colossus 2 usable as one run +0.34 [A]; GB300 third block running by 31 Oct +0.12 [R]; mean FP16 PF DCU -0.01 [A]; AI share of the unexplained customs excess -0.01 [A]; H20 share of China data-centre revenue FY25 +0.01 [A]

{'china_units': 0.99, 'china_EF': 0.94, 'M1': 0.96, 'M2': 0.97}