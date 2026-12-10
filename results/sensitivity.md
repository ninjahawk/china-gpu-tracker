| Assumption changed | Hard floor | Central (pool) | Note |
|---|---:|---:|---|
| Baseline | 88 | 284 | 87 UUIDs, 8-GPU servers, Chao1 over 44 benchmarks |
| Servers not fully populated / not 8-GPU | 87 | 284 | installed floor falls back to the observed count |
| Only site-attested GPUs count as 'in China' | 48 |  | 40 Ulanqab + 8 'sh' pods; the other 39 share the platform but name no site |
| 'sh' is not a mainland site | 40 |  | Ulanqab only (site code na130 confirmed) |
| Drop the 4 UUIDs that carry no device name / SM count | 88 | 278 | 83 UUIDs remain |
| Host-record benchmarks only |  | 154 | 48 UUIDs, freq {1: 39, 3: 3, 2: 6} |
| Device-record benchmarks only |  | 227 | 42 UUIDs, freq {1: 39, 2: 3} |
| Overlapping timed captures as one draw-without-replacement occasion |  | 306 | Chao1 95%: 196-529; uniform-pool simulation 269 |
| Uniform pool (every GPU equally likely) |  | 265 | 95%: 193-429 |
| Unequal propensities, CV 0.5 |  | 325 | 95%: 218-485 |
| Unequal propensities, CV 1.0 |  | 496 | 95%: 316-792 |
| Two pipelines as independent samples (Chapman) |  | 526 | n1=48, n2=42, overlap=3 |
