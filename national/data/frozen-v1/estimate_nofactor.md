| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 4,582 / 5,058 / 5,645 |
| china_EF_fp16 | 1,640 / 1,926 / 2,382 |
| china_H100e_k | 1,658 / 1,947 / 2,408 |
| china_H100e_geo_k | 2,374 / 2,698 / 3,191 |
| china_H100e_mem_k | 3,875 / 4,289 / 4,861 |
| hk_units_k | 30 / 48 / 66 |
| abroad_units_k | 90 / 223 / 548 |
| controlled_units_k | 4,854 / 5,381 / 6,052 |
| controlled_EF | 2,013 / 2,463 / 3,252 |
| us_units_k | 13,103 / 15,168 / 17,827 |
| us_EF_fp16 | 21,407 / 24,472 / 28,382 |
| us_H100e_k | 21,634 / 24,732 / 28,683 |
| us_controlled_EF | 27,056 / 30,600 / 35,315 |
| M1 | 9.92 / 12.67 / 15.75 |
| M1_controlled | 9.21 / 12.41 / 15.86 |
| M1_memory | 4.87 / 5.77 / 6.80 |
| M1_geo | 6.99 / 8.56 / 10.28 |
| M2 | 12.94 / 31 / 57 |
| cluster_us_EF | 914 / 1,235 / 1,511 |
| cluster_cn_EF | 22 / 38 / 90 |
| us_nvidia_EF | 14,674 / 16,488 / 18,429 |
| us_custom_EF | 5,622 / 7,846 / 11,277 |
| domestic_units_k | 2,662 / 3,029 / 3,492 |
| domestic_share_EF | 0.49 / 0.61 / 0.68 |
| days_llama_all_us | 0.04 / 0.05 / 0.06 |
| days_llama_all_cn | 0.53 / 0.65 / 0.77 |
| days_llama_one_us | 0.83 / 1.02 / 1.38 |
| days_llama_one_cn | 14.02 / 33 / 56 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 173 / 220 / 276 | 54 / 69 / 86 |
| A800 (FY24) | 107 / 147 / 197 | 33 / 46 / 61 |
| H800, H100 legal (FY24) | 84 / 105 / 129 | 83 / 104 / 127 |
| H20 | 1,072 / 1,215 / 1,380 | 159 / 180 / 204 |
| H200 licensed | 18.36 / 33 / 51 | 18.16 / 32 / 51 |
| AMD MI308 | 34 / 39 / 45 | 8.76 / 14.62 / 24 |
| NVIDIA, not sold under licence | 88 / 208 / 492 | 119 / 289 / 697 |
| Ascend to 2024 | 173 / 278 / 448 | 60 / 96 / 156 |
| Ascend 2025 | 166 / 310 / 580 | 81 / 153 / 291 |
| Ascend 2026 to Oct | 588 / 688 / 790 | 313 / 387 / 472 |
| T-Head Zhenwu | 595 / 671 / 821 | 74 / 128 / 226 |
| Cambricon cloud | 261 / 305 / 358 | 99 / 139 / 194 |
| Kunlunxin P800 | 84 / 148 / 262 | 29 / 51 / 90 |
| Hygon DCU | 140 / 255 / 468 | 43 / 83 / 159 |
| MetaX, Moore Threads, Biren, Iluvatar | 162 / 255 / 401 | 32 / 58 / 102 |

**china_units**: Ascend 2025, k +0.38 [A]; diverted hardware to Oct 2026, B$ +0.34 [A]; retirement per year -0.34 [A]; Hygon DCU T1, k +0.31 [A]; T1 share of Ascend units +0.26 [A]; four smaller makers, k +0.22 [R]; H20 price to NVIDIA, k$ -0.22 [R]
**china_EF**: diverted hardware to Oct 2026, B$ +0.65 [A]; diverted price per GPU with server, k$ -0.31 [R]; Ascend 2025, k +0.29 [A]; mean FP16 PF Zhenwu +0.21 [A]; T1 share of Ascend units +0.20 [A]; retirement per year -0.18 [A]; their mean FP16 PF +0.16 [A]
**M1**: diverted hardware to Oct 2026, B$ -0.53 [A]; Broadcom revenue per TPU, k$ -0.39 [A]; share of NVIDIA ex-China units inside the US +0.28 [A]; diverted price per GPU with server, k$ +0.26 [R]; Ascend 2025, k -0.22 [A]; mean BF16 PF per TPU +0.20 [A]; mean FP16 PF Zhenwu -0.16 [A]
**M2**: other Chinese cluster (Ascend or NVIDIA), EF -0.89 [A]; share of Colossus 2 usable as one run +0.31 [A]; GB300 third block running by 31 Oct +0.12 [R]; FP16 PF per card, Sugon 8000 -0.10 [A]; share usable as one run (CN) -0.09 [A]; diverted price per GPU with server, k$ +0.01 [R]; T1 share of Ascend units -0.00 [A]

{'china_units': 0.84, 'china_EF': 0.88, 'M1': 0.92, 'M2': 0.98}