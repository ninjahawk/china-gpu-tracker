# 06 Official capacity
Ministry of Industry and Information Technology: 2,185 EFLOP/s **FP16** at 30 June 2026, 2,592 EFLOP/s at 30 September 2026 (FP16 too, by the head of a ministry institute, row Y04). China Mobile 112.7 EFLOP/s FP16 at 30 June 2026.
**Use.** Check, never added. Our frozen estimate for training-class chips in October 2026 is below the September figure. The ministry's scope is not published in detail; it may contain inference cards and older hardware, and it counts nameplate capacity.

**What the figure probably counts (added 29 December 2026).** The ministry's research institute CAICT prints its method in the white paper of September 2023: "我国智能算力=∑近六年（年 AI 服务器出货规模*当年 AI 服务器平均算力）", the sum over the last six years of AI servers shipped times their average computing power (row K22). A figure of that kind contains inference servers, counts what was shipped and not what runs, and takes nothing off for retired machines. The 2023 paper converts to FP32; the ministry states FP16 for June 2025 (788) and June 2026 (2,185).
On that basis our estimate was about 2,170 EFLOP/s (1,550 to 3,080) in version 1.1; the current value is `six_year_gross_EF` in `data/tiers.json`. **Open:** no page was found on which the ministry itself says how it counts.

**Correction, 31 December 2026: the figure is called capacity in use.** The institute's report of September 2026 gives the same 2,185 EFLOP/s as "在用智能算力规模" (intelligent computing capacity in use, FP16), next to 15.56 million racks in use (row Y05). A number for centres in use speaks against the formula above, which adds up shipments. But another report of the institute calls the 2025 figure of the same series "built" (row Y08), so the words alone do not settle it. The question is open, and we no longer say that the formula explains half of the gap. A report of the same institute describes a survey in early 2025 in which localities listed every project built, under construction and planned (row Y09). It does not say that the national figure is the sum of that list, or whether anything is retired after six years.
Compared on the basis "in use, training and inference", our middle value is about 2,070 EFLOP/s (1,470 to 2,970; `T1_T2_EF` in `data/tiers.json`), and the ministry's figure is about 25 % higher and inside our interval.

| part of the national figure | EFLOP/s | date | row |
|---|---:|---|---|
| whole country | 1,590 / 1,882 / 2,185 / 2,592 | end 2025 / Mar / Jun / Sep 2026 | K24 Y08 Y10, Y03, Y05, Y04 |
| eight national hubs | 1,388 (87.3 %) | 2025 | Y08 |
| east / centre / west / north-east | 55.9 / 10.6 / 32.6 / 0.9 % | Jun 2026 | Y07 |
| Hebei, first in the country | 556.1 (25 %) | Jun 2026 | Y06 |
| China Mobile | 112.7 (5 %) | Jun 2026 | M03 |
| China Telecom, own | 70.8 (3 %) | Sep 2026 | Y24 |
| China Unicom | over 45 (2 %) | Jun 2026 | Y11 |

The parts overlap and are never added to the total or to each other. The three operators hold about one tenth. No table for all provinces was found.
**Growth.** The ministry's figure grew by about 1,000 EFLOP/s from January to September 2026. Our middle values for chips that arrived in January to October 2026 give about 750, with the 2026 part of five makers assumed (`src/check_2026.py`). The two are not the same thing: the ministry's covers nine months and includes inference, ours covers ten months of training chips.
