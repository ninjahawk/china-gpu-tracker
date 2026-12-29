# 06 Official capacity
Ministry of Industry and Information Technology: 2,185 EFLOP/s **FP16** at 30 June 2026, 2,592 EFLOP/s at 30 September 2026 (precision not repeated). China Mobile 112.7 EFLOP/s FP16 at 30 June 2026.
**Use.** Check, never added. Our frozen estimate for training-class chips in October 2026 is below the September figure. The ministry's scope is not published in detail; it may contain inference cards and older hardware, and it counts nameplate capacity.

**What the figure probably counts (added 29 December 2026).** The ministry's research institute CAICT prints its method in the white paper of September 2023: "我国智能算力=∑近六年（年 AI 服务器出货规模*当年 AI 服务器平均算力）", the sum over the last six years of AI servers shipped times their average computing power (row K22). A figure of that kind contains inference servers, counts what was shipped and not what runs, and takes nothing off for retired machines. The 2023 paper converts to FP32; the ministry states FP16 for June 2025 (788) and June 2026 (2,185).
On that basis our estimate is `six_year_gross_EF` in `data/tiers.json`. **Open:** no page was found on which the ministry itself says how it counts.
