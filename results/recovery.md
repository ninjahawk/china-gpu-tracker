| Allocation mechanism (simulated, true N known) | True N | Chao2: median error | Chao2: 95% coverage | Uniform MLE: median error | Uniform: 95% coverage |
|---|---:|---:|---:|---:|---:|
| uniform | 250 | -4% | 95% | +0% | 97% |
| uniform | 800 | -16% | 92% | +3% | 96% |
| uneven use (gamma CV 1) | 250 | -38% | 40% | -45% | 9% |
| uneven use (gamma CV 1) | 800 | -48% | 38% | -47% | 41% |
| sticky reuse (30% of draws repeat a recent board) | 250 | -51% | 15% | -59% | 0% |
| sticky reuse (30% of draws repeat a recent board) | 800 | -79% | 0% | -83% | 0% |
| anti-reuse (avoids last 20 boards used) | 250 | +24% | 86% | +46% | 74% |
| anti-reuse (avoids last 20 boards used) | 800 | +16% | 90% | +47% | 91% |
| two pipelines on 70%-disjoint sub-pools | 250 | -11% | 92% | -10% | 95% |
| two pipelines on 70%-disjoint sub-pools | 800 | -16% | 88% | -10% | 93% |
