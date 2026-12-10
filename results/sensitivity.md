| Assumption changed | Hard floor | Central (pool) | Note |
|---|---:|---:|---|
| Baseline | 96 | 310 | 90 UUIDs, 8-GPU servers, Chao2 over 49 occasions |
| Servers not fully populated / not 8-GPU | 90 | 310 | installed floor falls back to the observed count |
| Only site-attested GPUs count as 'in China' | 48 |  | 40 Ulanqab + 8 'sh' pods; the rest share the platform but name no site |
| 'sh' is not a mainland site | 40 |  | Ulanqab only (site code na130 confirmed) |
| Drop the 4 UUIDs that carry no device name / SM count | 88 | 307 | 86 UUIDs remain |
| Overlapping timed captures as one occasion |  | 366 | Chao2 95%: 223-659; 30 occasions |
| Whole 10-29 Nsight batch (both arms) as one occasion |  | 402 | Chao2 95%: 238-746; 25 occasions |
| 10-21 validation runs as one occasion |  | 293 | Chao2 95%: 192-494; 45 occasions |
| Both batches as one occasion each |  | 369 | Chao2 95%: 225-665; 21 occasions |
| Uniform pool, simulated benchmark design |  | 249 | 95%: 176-365 |
| Uneven use across boards, CV 0.5 (upper-side scenario) |  | 299 | 95%: 224-495 |
| Uneven use across boards, CV 1.0 (upper-side scenario) |  | 462 | 95%: 323-758 |
| Two pipelines as independent samples, Chapman (upper-side scenario) |  | 526 | n1=48, n2=42, overlap=3; pipelines partly use different pools, which inflates this |
