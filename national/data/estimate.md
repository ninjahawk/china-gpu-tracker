| quantity | 10 % / median / 90 % |
|---|---|
| china_units_k | 3,990 / 5,460 / 7,490 |
| china_EF_fp16 | 1,483 / 2,096 / 3,012 |
| china_H100e_k | 1,499 / 2,119 / 3,044 |
| china_H100e_geo_k | 2,110 / 2,932 / 4,117 |
| china_H100e_mem_k | 3,385 / 4,647 / 6,409 |
| hk_units_k | 30 / 48 / 66 |
| abroad_units_k | 90 / 223 / 548 |
| controlled_units_k | 4,299 / 5,795 / 7,847 |
| controlled_EF | 1,919 / 2,665 / 3,780 |
| us_units_k | 11,620 / 15,215 / 19,990 |
| us_EF_fp16 | 18,880 / 24,549 / 32,006 |
| us_H100e_k | 19,081 / 24,809 / 32,346 |
| us_controlled_EF | 23,746 / 30,745 / 39,940 |
| M1 | 7.49 / 11.70 / 18.08 |
| M1_controlled | 7.48 / 11.51 / 17.52 |
| M1_memory | 3.55 / 5.36 / 8.04 |
| M1_geo | 5.18 / 7.91 / 12.02 |
| M2 | 12.94 / 31 / 57 |
| cluster_us_EF | 914 / 1,235 / 1,511 |
| cluster_cn_EF | 22 / 38 / 90 |
| us_nvidia_EF | 12,825 / 16,467 / 21,113 |
| us_custom_EF | 5,255 / 7,862 / 12,017 |
| domestic_units_k | 2,363 / 3,269 / 4,544 |
| domestic_share_EF | 0.49 / 0.61 / 0.68 |
| days_llama_all_us | 0.04 / 0.05 / 0.07 |
| days_llama_all_cn | 0.42 / 0.60 / 0.85 |
| days_llama_one_us | 0.83 / 1.02 / 1.38 |
| days_llama_one_cn | 14.02 / 33 / 56 |

| chip family (mainland) | units, thousand | EFLOP/s FP16 |
|---|---|---|
| A100 (2020-Jan 2023) | 162 / 236 / 343 | 51 / 74 / 107 |
| A800 (FY24) | 103 / 158 / 239 | 32 / 49 / 75 |
| H800, H100 legal (FY24) | 78 / 112 / 161 | 77 / 111 / 160 |
| H20 | 948 / 1,308 / 1,808 | 140 / 194 / 268 |
| H200 licensed | 18.40 / 35 / 60 | 18.21 / 34 / 59 |
| AMD MI308 | 30 / 42 / 58 | 8.74 / 15.73 / 28 |
| NVIDIA, not sold under licence | 90 / 224 / 559 | 122 / 311 / 788 |
| Ascend to 2024 | 171 / 299 / 525 | 59 / 104 / 183 |
| Ascend 2025 | 167 / 334 / 667 | 81 / 165 / 335 |
| Ascend 2026 to Oct | 530 / 737 / 1,026 | 290 / 416 / 595 |
| T-Head Zhenwu | 528 / 736 / 1,045 | 74 / 138 / 262 |
| Cambricon cloud | 235 / 328 / 459 | 96 / 150 / 233 |
| Kunlunxin P800 | 84 / 159 / 303 | 29 / 55 / 104 |
| Hygon DCU | 140 / 275 / 539 | 43 / 89 / 183 |
| MetaX, Moore Threads, Biren, Iluvatar | 160 / 274 / 472 | 32 / 62 / 118 |

**china_units**: China model error (missed channels, bias) +0.94 [A]; Ascend 2025, k +0.13 [A]; diverted hardware to Oct 2026, B$ +0.11 [A]; retirement per year -0.11 [A]; Hygon DCU T1, k +0.10 [A]; T1 share of Ascend units +0.09 [A]; H20 price to NVIDIA, k$ -0.07 [R]
**china_EF**: China model error (missed channels, bias) +0.83 [A]; diverted hardware to Oct 2026, B$ +0.35 [A]; diverted price per GPU with server, k$ -0.17 [R]; Ascend 2025, k +0.15 [A]; mean FP16 PF Zhenwu +0.10 [A]; T1 share of Ascend units +0.10 [A]; retirement per year -0.09 [A]
**M1**: China model error (missed channels, bias) -0.66 [A]; US model error +0.49 [A]; diverted hardware to Oct 2026, B$ -0.28 [A]; Broadcom revenue per TPU, k$ -0.20 [A]; share of NVIDIA ex-China units inside the US +0.15 [A]; diverted price per GPU with server, k$ +0.14 [R]; Ascend 2025, k -0.11 [A]
**M2**: other Chinese cluster (Ascend or NVIDIA), EF -0.89 [A]; share of Colossus 2 usable as one run +0.31 [A]; GB300 third block running by 31 Oct +0.12 [R]; FP16 PF per card, Sugon 8000 -0.10 [A]; share usable as one run (CN) -0.09 [A]; diverted price per GPU with server, k$ +0.01 [R]; T1 share of Ascend units -0.00 [A]

{'china_units': 0.99, 'china_EF': 0.97, 'M1': 0.98, 'M2': 0.98}