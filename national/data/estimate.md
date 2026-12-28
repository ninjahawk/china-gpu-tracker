| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 3,273 / 4,640 / 6,565 |
| china_EF_fp16 | 1,237 / 1,794 / 2,607 |
| china_H100e_k | 1,250 / 1,813 / 2,634 |
| china_H100e_geo_k | 1,755 / 2,510 / 3,590 |
| china_H100e_mem_k | 2,807 / 3,977 / 5,629 |
| hk_units_k | 30 / 48 / 66 |
| abroad_units_k | 90 / 222 / 552 |
| controlled_units_k | 3,823 / 5,307 / 7,373 |
| controlled_EF | 1,763 / 2,489 / 3,556 |
| us_units_k | 11,452 / 14,986 / 19,758 |
| us_EF_fp16 | 18,720 / 24,330 / 31,792 |
| us_H100e_k | 18,918 / 24,588 / 32,129 |
| us_controlled_EF | 23,541 / 30,465 / 39,707 |
| M1 | 8.60 / 13.57 / 21 |
| M1_controlled | 7.90 / 12.25 / 18.88 |
| M1_memory | 4.03 / 6.19 / 9.55 |
| M1_geo | 5.92 / 9.17 / 14.25 |
| M2 | 15.63 / 44 / 74 |
| M2_if_unrecorded_larger_cluster | 7.76 / 24 / 53 |
| customs_excess_2023_25_BUSD | 51 / 51 / 51 |
| diverted_BUSD | 8.63 / 14.59 / 22 |
| DeepSeek_V3_days_us | 0.08 / 0.10 / 0.29 |
| DeepSeek_V3_days_cn | 3.49 / 4.86 / 7.01 |
| cluster_us_EF | 390 / 1,126 / 1,475 |
| cluster_cn_EF | 16.40 / 24 / 33 |
| us_nvidia_EF | 12,658 / 16,254 / 20,862 |
| us_custom_EF | 5,252 / 7,858 / 12,027 |
| domestic_units_k | 1,913 / 2,754 / 3,960 |
| domestic_share_EF | 0.50 / 0.59 / 0.66 |
| days_llama_all_us | 0.04 / 0.05 / 0.07 |
| days_llama_all_cn | 0.48 / 0.70 / 1.02 |
| days_llama_one_us | 0.85 / 1.12 / 3.22 |
| days_llama_one_cn | 38 / 53 / 77 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 135 / 203 / 305 | 42 / 63 / 95 |
| A800 (FY24) | 79 / 125 / 195 | 25 / 39 / 61 |
| H800, H100 legal (FY24) | 60 / 89 / 132 | 59 / 88 / 131 |
| H20 | 797 / 1,135 / 1,617 | 118 / 168 / 239 |
| H200 licensed | 16.85 / 32 / 57 | 16.68 / 32 / 56 |
| AMD MI308 | 25 / 36 / 52 | 7.46 / 13.62 / 25 |
| NVIDIA, not sold under licence | 105 / 222 / 445 | 142 / 306 / 633 |
| Ascend to 2024 | 133 / 241 / 436 | 46 / 83 / 152 |
| Ascend 2025 | 130 / 269 / 552 | 63 / 133 / 277 |
| Ascend 2026 to Oct | 401 / 596 / 873 | 220 / 335 / 504 |
| T-Head Zhenwu | 444 / 640 / 935 | 71 / 128 / 235 |
| Cambricon cloud | 198 / 285 / 411 | 81 / 130 / 207 |
| Kunlunxin P800 | 72 / 138 / 267 | 25 / 48 / 92 |
| Hygon DCU | 120 / 239 / 475 | 37 / 77 / 160 |
| MetaX, Moore Threads, Biren, Iluvatar | 136 / 237 / 416 | 29 / 56 / 106 |

**china_units**: China model error (missed channels, bias) +0.94 [A]; T1 packages per stated Ascend unit +0.12 [A]; share of China-booked and Chinese-made chips inside the mainland +0.12 [A]; Ascend 2025, k +0.11 [A]; retirement per year -0.10 [A]; Hygon DCU T1, k +0.09 [A]; Zhenwu May-Oct 2026, k +0.07 [A]
**china_EF**: China model error (missed channels, bias) +0.87 [A]; diverted price per GPU with server, k$ -0.20 [R]; AI share of the unexplained customs excess +0.18 [A]; T1 packages per stated Ascend unit +0.15 [A]; Ascend 2025, k +0.13 [A]; share of China-booked and Chinese-made chips inside the mainland +0.11 [A]; diverted hardware Jan-Oct 2026, B$ +0.11 [A]
**M1**: China model error (missed channels, bias) -0.71 [A]; US model error +0.47 [A]; Broadcom revenue per TPU, k$ -0.20 [A]; diverted price per GPU with server, k$ +0.16 [R]; AI share of the unexplained customs excess -0.14 [A]; share of NVIDIA ex-China units inside the US +0.14 [A]; T1 packages per stated Ascend unit -0.12 [A]
**M2**: FP16 PF per card, Sugon 8000 -0.38 [A]; share usable as one run (CN) -0.34 [A]; share of Colossus 2 usable as one run +0.34 [A]; GB300 third block running by 31 Oct +0.11 [R]; share of last quarter installed -0.00 [A]; share of licensed H200 inside mainland +0.00 [A]; four smaller makers, k +0.00 [R]

{'china_units': 0.99, 'china_EF': 0.96, 'M1': 0.97, 'M2': 0.97}