1. MAJOR. Amendment 7 and `src/estimate.py` line `mc=ln(...,.80,1.45)`, against `mu` at .80/1.25. The factor was set after the first total, and its China median of 1.08 is fitted to MIIT.
   - Without the factor the China median is 1,926 EF and M1 is 12.67. With it they are 2,096 EF and 11.70, so China is 8.8% higher and M1 7.7% lower.
   - The 1.08 skew has no US counterpart. With the same .80/1.45 on both sides M1 is 12.6.
   - The customs residual is already in the smuggled family, so it cannot also justify the factor.
   - Measured on the log scale, the two factors are 71% of the variance of M1 (0.084 of 0.119), so the interval is mostly the factor's width, which is chosen by hand. With .6/1.8 and .6/1.5 M1 is 5.4 to 24.3 (lower bound -28%, upper +35%). If the two factors share one draw, M1 is 9.9 to 15.7.
   - Fix: both medians 1.0, report with and without the factor, and state that the width is assumed.

2. MAJOR. "MIIT is only a check" (amendment 5, `LEDGER.csv` M01/M02) is not what happened. PREREG section 8 says the estimate is reopened when a check exceeds the 90th percentile.
   - The no-factor 90th percentile is 2,382 and M01 is 2,592. The factor moves the 90th percentile to 3,012, so M01 now sits at the 78th percentile.
   - M01 gives no precision. M02 does: 2,185 EF FP16 at 30 June. Our 31 October median of 2,096 sits at the 56th percentile of that June figure.
   - Fix: reopen the estimate as section 8 says, or drop the MIIT justification.

3. MAJOR. "The US could train the same model N times faster" does not follow from M1 (11.7).
   - One training run uses one cluster, which is M2 (31.5, interval 12.9 to 57). M1 is below M2 in 90% of draws.
   - The M2 denominator is `alt=ln(15,90)`, noted "no record states one". It correlates -0.89 with M2 and breaks PREREG section 6 (first-hand operating clusters only).
   - Chinese compute is split over 15 incompatible families, and no corrections table exists.
   - Fix: give N as M2 with an honest denominator, or reword to "national FP16 stock".

4. MAJOR. M2 numerator, `C01`: 440,000 GB300 rests on the owner's own post. The prospectus confirms only 110k GB200 and 110k GB300.
   - On the prospectus alone `cl_us` falls from 1,235 to 411 EF and M2 from 31.5 to 10.4 (4.3 to 18.7). That is -67%.
   - The China side must have a first-hand record to count, so this is asymmetric.

5. MINOR. Units after the as-of date: `avgo=3.8+12.2+20.1+58.2`. The 58.2 is the full FY26 and includes U032 (22.3, "AFTER as-of, context only").
   - That is 24% of the TPU base. Removing it gives US EF 24,549 to 23,275 (-5.2%) and M1 11.08.
   - TPU price (6 to 14 k$) is a bare assumption, and TPUs are about 22% of US EF.

6. MINOR. Ascend. H01 is a statement of 12 December 2026 and its unit is undefined (a 910C has two dies). It is scaled by an assumed 0.79 share.
   - Ascend 2026 is 416 EF, 20% of China EF.
   - `a25` (220 to 750k) lies wholly above the supernode figure (H03: 300 sets x 384 = 115k). It also lies above the cap the code cites as "R H04", and there is no H04 row in the ledger. The code also cites S10, which is also missing.
   - Counting H01 in dies (-208 EF) and capping `a25` at 200k (-83 EF) together gives -14% on China EF.

7. MINOR. `H20`: the `+4.6` has no sales row. N11 is a 4.5 B$ charge for H20 that could not be shipped, and N12 is a fall of 4 B$.
   - Removing it gives China units 5,460 to 5,062 (-7.3%), EF -2.8% and M1 +2.9%.

8. MINOR. Foreign-located chips counted as mainland (overlap rule 4 is not coded).
   - N01 and N02 (billed to China including Hong Kong) go 100% to CN-M, with no Hong Kong or abroad deduction.
   - Ascend (H01) and Zhenwu (T-H1) are "mostly CN-M" and are booked 100% mainland.
   - `cwU = cnU+hk+ab` then adds `ab` on top, built on X01 (a Singapore supplier). M1_controlled therefore double counts the part of `ab` that is already in China-billed revenue.
   - A 10% leak in Ascend and Zhenwu (658 EF) is about -3% of China EF.

9. MINOR. T1 filter. T-H1 gives no model mix, and Zhenwu's FP16 lower bound of .11 PF is below TPP 2,000 (125 TFLOP/s).
   - Zhenwu (736k units, 138 EF) and the small makers (.1 to .4 PF, 62 EF) are not filtered. Together that is about 9.5% of EF, partly T2.
   - Cambricon is revenue divided by price (D001 mixes cloud and edge).

10. MINOR. The smuggled family is 311 EF, 15% of China EF, and the code cites only T01-T09 (2020 to 2022 baseline) for the 5.5 to 26 B$ input.
   - The 2023 to 2025 residual (T10-T19, for example 15.6 B$ in 2024) is never computed in any file. Amendment 3 therefore rests on an unshown calculation.
   - Customs data (S2) are the same units as legal sales. E016 and X01 (Malaysia/Singapore) may be counted in both `smv` and `ab`.
   - There is no second route per family, so the section 4 mixture rule is never tested.

11. MINOR. PROVEN rows.
   - No P-b row meets PREREG section 3, which needs a stated number of units for a delivery.
   - E001 to E003 and E015 state value or nothing. E030 is low-confidence, second-hand and partly ALLEGED. E026 is a Taiwanese seizure, so nothing was delivered to China.
   - I01 to I05 (46 UUIDs) say "place not shown", so they do not tie a board to a place as P-a requires. I10 and I11 (103 UUIDs, "high") are not in `uuid_census.csv`, which holds only 58 rows. Their identity as B300 or H200 rests on one third-party tracker.
   - No effect on the medians.

12. MINOR. US Hopper `hop=4000`, "ex China" (G01, "scope read from press"). If it includes the China Hopper units modelled (about 1.4M), `hop=2600` gives US EF -3% and M1 11.34.

VERDICT: stands with changes
