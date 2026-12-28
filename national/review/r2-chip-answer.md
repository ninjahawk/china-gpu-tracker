1. **MAJOR, M2, `src/estimate.py` line `cl_cn=np.maximum(cl_cn,alt)`.** The Chinese largest cluster is a pure assumption in most draws. PREREG §6 says a cluster counts only if a first-hand source says it is operating. The only such record is C02, the Sugon 8000 with 100,000 cards. The code takes the larger of the C02 figure and `alt`, a lognormal of 15 to 90 EF flagged "no record states one". The C02 figure is about 24 EF (100k × 0.3 PF × 0.8). `alt` has a median of about 37 EF, so it sets the denominator in most draws; the output median is 38 EF. The sensitivity table shows `alt` at -0.89 for M2. By my hand calculation (the script was not re-run), a record-only denominator gives M2 of about 50 against the stated 31 (+60 %), and a wider interval. Fix: drop `alt` from the headline and report it as a separate scenario.

2. **MAJOR, M2, C01 vs G01.** G01's "6 million Blackwell counted as two GPUs per package" is halved to packages. C01's "110k GB200 and 440k GB300" is used as packages at 2.5 PF each, with no check. GB200 and GB300 are names of superchips, each holding two Blackwell packages. If the xAI counts are superchips, the US cluster doubles and M2 goes from 31 to about 62 (+100 %), above the stated 90th percentile of 57. Fix: add a ledger row stating the unit of the C01 count, or carry a draw that includes the 2× case.

3. **MAJOR, Ascend lines (`a25`, `a26`, H01, H03, H04, H05, H02, S11).**
   - H01, the source for 2026, is dated 12 Dec 2026, after the 31 Oct as-of date. Its unit is "undefined" per its own row. If it counts dies, `a26` halves; a 910C package has two dies.
   - The 2025 median is 406k gross. H04 gives at most 200k; H03 gives 300 sets, about 115k 910C. The prior is ASSUMPTION "between" them.
   - The only record-based ceiling is H02: 1,000 sets × 384 = 384k 910C by September 2026. The model has about 1.07M T1 units for 2025 and 2026.
   - Setting `a26` to 500 and `a25` to 200k cuts Ascend EF from about 580 to about 270. That is about -15 % on China EF and about +18 % on M1. Fix: cap `a25` at the H04 and set-count range, or take `a26` from H05/H02 rather than H01.

4. **MINOR, asymmetric model-error factor, `mc` vs `mu`.** China gets a median of 1.08 (0.80 to 1.45) and the US 1.00 (0.80 to 1.25). Amendment 7 chose this after the first total was seen and MIIT's 2,592 EF exceeded the 90th percentile. The two countries are not treated the same way. By PREREG's own figures, China EF rises about 9 % and M1 falls from 12.7 to 11.7 (-8 %). Fix: use the same median for both, or show both runs side by side.

5. **MINOR, Broadcom, `avgo=…+58.2` and U073.** 58.2 is the full fiscal year 2026, which includes Q4 of 22.3. U032 is labelled "AFTER as-of date, context only", and U073's 75 % share is also from the quarter to 1 Nov 2026. With Q4 removed (35.9 instead of 58.2), TPU units fall by about 24 %. By my hand estimate that is about -1,200 EF, or -5 % on the US total and on M1. Fix: use 35.9 and a share from the quarter to August.

6. **MINOR, H20, `+4.6+.06` in `C['H20']`.** No ledger row gives $4.6 B of H20 sales. N11 is a $4.5 B charge for H20 "that could not be shipped", and its own `counts_what` says "not units in China". If the 4.6 is that charge, the H20 line loses about 420k units. That is about -8 % on China units and about -60 EF (-3 %). Fix: add a sales row or remove the 4.6.

7. **MINOR, Hopper scope, `hop=4000×…`.** G01 is "med: scope read from a trade press report". The label "ex China" is the analyst's. If the 4M includes H20 (the model's own gross H20 count is about 1.3M), the US Hopper line is overstated by roughly 600 EF (-2.5 % on the US total) and the units appear on both sides. Fix: find the primary text of the statement.

8. **MINOR, networking in the China revenue lines.** The US uses `cs` (0.83) to strip networking from data-centre revenue. The China FY21 to FY24 lines (`dc2122`, `fy24`) use total data-centre revenue with only a T1 share. This overstates those lines by about 15 %, which is about -35 EF (-2 %) on China EF. Separately, the FY21-22 China share (0.21) is tagged "R N03", but N03 gives only FY23 and FY24.

9. **MINOR, smuggled family.** The input is tagged "A sized from R T01-T09", which are the 2020 to 2022 rows. The 2023 to 2025 rows that carry the residual are T10 to T19. Chip-bearing HS codes 8471.50/80 from Taiwan, Malaysia and Mexico run about 9.6, 22.3 and 26.4 B$ for 2023, 2024 and 2025. 2026 has no customs data at all. The range 5.5 to 26 B$ (median about 12) has no stated subtraction and no assumed AI share, although amendment 3 requires one. The family is 311 EF (15 % of China EF), and its median could move either way. Fix: print the residual arithmetic.

10. **MINOR, FP16 per chip.** `mean FP16 PF 2026` for Ascend is 0.56, while S11 gives 0.781 for the 910C, which H05 and H02 say is the 2026 mainstream. At 0.70, China EF rises about 5 %. Hygon uses a mode of 0.30 with no SPEC row. Zhenwu, Kunlun, Cambricon and MI308 also have no SPEC row; all are ASSUMPTION.

11. **MINOR, T1 test on US custom chips.** `oth` ("Maia, MTIA and others") is counted at 0.8 PF per unit. MTIA v1 and v2 (U053, U054) are 0.05 and 0.18 PF with LPDDR and no HBM, which is T2 under PREREG §2. The effect is under 1 % of the US total.

12. **MINOR, Chinese run in days.** PREREG §6 requires days for one Chinese run with stated GPU-hours. `days_llama_*` only recomputes Llama 3.1 405B for both countries, so the Chinese run is missing.

VERDICT: stands with changes
