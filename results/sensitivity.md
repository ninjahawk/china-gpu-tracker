| Assumption changed | Hard floor | Central (pool) | Note |
|---|---:|---:|---|
| Baseline | 96 | 310 | 90 UUIDs, 8-GPU servers, Chao2 over 49 occasions |
| Servers not fully populated / not 8-GPU | 90 | 310 | installed floor falls back to the observed count |
| Only site-attested GPUs count as 'in China' | 48 seen / 56 installed |  | 40 Ulanqab + 8 'sh' pods; installed figure assumes full 8-GPU servers and disjoint clusters |
| 'sh' is not a mainland site | 40 seen / 48 installed |  | Ulanqab only (site code na130); installed figure assumes full 8-GPU servers and that the two wlcb clusters do not share servers |
| Drop the 4 UUIDs that carry no device name / SM count | 88 | 307 | 86 UUIDs remain |
| 16 simultaneously running Nsight captures as one occasion |  | 311 | Chao2 95%: 200-534; 50 occasions |
| 10-21 validation runs as one occasion |  | 293 | Chao2 95%: 192-494; 45 occasions |
| Both of the above |  | 293 | Chao2 95%: 192-494; 46 occasions |
| Uniform pool, simulated benchmark design |  | 249 | 95%: 172-386 |
| Uneven use across boards, CV 0.5 |  | 299 | 95%: 212-499 |
| Uneven use across boards, CV 1.0 (upper-side scenario) |  | 462 | 95%: 308-780 |
| Two pipelines as independent samples, Chapman (upper-side scenario) |  | 526 | n1=48, n2=42, overlap=3; pipelines partly use different pools, which inflates this |
