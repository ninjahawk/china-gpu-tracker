| # | Claim in the post | What our run finds | Status |
|---|---|---|---|
| 1 | L20D reports CC 10.3, 148 SMs, 287,428,771,840 B, PCI id 0x26BA10DE / subsystem 0x1957, extended id 0x3182 | 201 ncu device records, 1 distinct signature(s): NVIDIA L20D, CC 10.3, 148 SMs, 287,428,771,840 B, id 0x26BA10DE, subsys 0x1957, ext 0x3182 | **MATCH** |
| 2 | Extended device id 0x3182 is the B300 SXM6 AC in NVIDIA's driver 580.105.08 chip list | 0x3182 -> 'NVIDIA B300 SXM6 AC'; 0x26BA -> ['NVIDIA L20 (subsys 1957)', 'NVIDIA L20 (subsys 1990)'] | **MATCH** |
| 3 | Compute capability 10.3 = GB300 / B300 | NVIDIA table row 10.3: 'NVIDIA GB300 NVIDIA B300 NVIDIA GB300 (DGX Station)' | **MATCH** |
| 4 | Memory clock x bus width = 7672 GB/s (above the 6500 GB/s cap) | 3.996 GHz x 2 (DDR) x 7680 bit / 8 = 7672 GB/s | **MATCH** |
| 5 | UUID 153af237-... sits at PCI 0000:EB:00.0 and is an L20D | buses=EB, names=NVIDIA L20D | **MATCH** |
| 6 | Searching the UUID gives host agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694 | hosts=agate-l20d-asi-wlcb-lj-01-1-0-v1-tct5f-worker-d7da-worker-5n694 | **MATCH** |
| 7 | 87 different GPU UUIDs (in the 2026-10-30 kernel wiki) | 87 distinct UUIDs in the 2026-10-30 wiki; 3 more appear only in nvidia-smi output of the 2026-10-21 validation runs, for 90 in the whole snapshot | **MATCH** |
| 8 | 20 profile captures | 20 Nsight capture folders in the 2026-10-30 wiki (plus 1 in the 2026-10-19 wiki); 20 of them carry start/finish timestamps | **MATCH** |
| 9 | All hosts are L20D-labelled Agate pods | host labels: {'l20d': 48}; clusters: {'asi-sh-ai-infra-lj-01': 8, 'asi-wlcb-ai-infra-lj-01': 25, 'asi-wlcb-lj-01': 15} | **MATCH** |
| 10 | Every GPU with a name or SM count is an L20D / 148-SM part | 0 with another name, 0 with another SM count; 4 UUIDs carry neither | **MATCH** |
| 11 | HANDOFF_BF16_20260925.md line 125: machines 144/145, each 8xB300; L20D is not an L20 | 实验机器为同集群的144/145，每台8×B300。机器名 L20D 不代表 L20 GPU。源码、权重、日志和缓存均在本地 SSD5。完整操作路径、容器名、PID/端口和恢复方式写在本机配套 `OPERATIONS_PRIVATE.md`，不要从旧会话复制过期 PID 直接 kill。 | **MATCH** |
| 12 | atrex detect_arch(): B300 reporting as L20D is 'DESENSITIZED' | DESENSITIZED (e.g. a B300 reporting as 'L20D') | **MATCH** |
| 13 | GLM-5.3 calibration for WLCB l20d_wlcb_zhipu | `glm53-calibration.json` 保存 WLCB `l20d_wlcb_zhipu` 的近似标定，不能作为所有 GLM 硬件的通用公式。 | **MATCH** |
| 14 | Dashboard asi_wlcb_ai_infra_lj_01, deployment under site code na130 | asi_wlcb_ai_infra_lj_01/log?ip=10.46.133.123&fp=/slave/whale_prod_GLM-5_2-online-quant-l20d_GLM-5_2-online-quant-l20d_na130_auto_tpm_g00.prefill_part0_S396888_3... | **MATCH** |
| 15 | Site code na130 = Ulanqab (Alibaba region table) | cn-wulanchabu-na130-a01 \n \n \n 华北 6（乌兰察布） \n \n \n China (Ulan | **MATCH** |
| 16 | L20C = CC 10.0 / 148 SM part (B200 class) | 验收配置：L20C 8 卡，CUDA Runtime CC 10.0 / 148 SM，D 端 TP1/DP8/EP8， | **MATCH** |
| 17 | L20A = GB200 | 2026-11-09；GC MoE 0.5.0；DeepGEMM MegaMoE 2.8.2+local；32 × NVIDIA GB200（设备报告名 L20A，compute capability 10.0），CUDA Graph。FP8 激活、FP4 routed 权重。 | **MATCH** |
| 18 | L20Z = H100 | \| 硬件 \| 8 × NVIDIA L20Z（H100），每卡 132 SM、81559 MiB；GPU 间 NV18 互连 \| | **MATCH** |
| 19 | Sep-28 PyTorch trace in rtp-llm shows L20D with CC 10.3, 287.4 GB, 148 SMs | trace path is not present in any rtp-llm commit we could locate (the k3 handoff tree was removed); the same properties are read directly from the 201 Nsight device records above | **NOT FOUND** |
