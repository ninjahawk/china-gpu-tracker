**Findings**

**1. MAJOR — interval width, `tiers.py` (T2, T3, T4, total).** PREREG section 4 says the interval is at least a factor of 4 wide unless records pin it. Amendment 10 does not relax this, and no record pins T2 to T4 (every input in `tiers.json` is basis A). The 10th-to-90th ratios in `tiers.json` are T2 2.4, T3 2.5, T4 2.1 and total 2.0. Widened to 4 around the median, T4 becomes about 54 to 215 M (low −27 %, high +38 %). T2 and T3 high bounds rise about 40 %. Smallest fix: set each tier error factor so the 10/90 ratio is at least 4.

**2. MAJOR — FP16 per card, `f4 = tri(.03,.05,.08)`.** Ledger rows K12 and K13 are top cards at the headline tensor rate. K12's quote shows 330.3 for the 4090 against 660.6 sparse. GeForce is about half that at FP32 accumulate, which is the basis of the H100 figure of 0.9895 PF. The installed base is mostly low-end. Pascal and GTX 16 cards have no tensor cores. A mean of 50 TFLOP/s is an RTX 3060-class card, not the stock mean. With a mean of 0.02 PF, T4 EF falls from 5,648 to about 2,150 (−62 %). K14 is an A10, so it supports T2 only. Smallest fix: weight a spec per generation by the shipped mix, and show the FP16-accumulate and FP32-accumulate values separately.

**3. MAJOR — one total of all cards, `tiers.py` (`tot`, `allF`, `T1_share_units`; `tiers.json` `total_k`, `total_EF`).** It adds HBM training packages to gaming cards: 119 M units, 8,039 EF. Gaming cards are 71 % of that EF. That is 4.5 times T1 and 3.1 times the 2,592 EF MIIT figure. PREREG section 2 says tiers are never added without conversion, and amendment 10 says T2 to T4 are not training capacity. "T1 is 3.9 % of cards" invites the wrong reading. Smallest fix: delete these three outputs. If a sum is wanted, give T1+T2 only (1,993 EF; 1,429 to 2,812).

**4. MAJOR in size, no rule breach — T4 cross-checks.** The rule was applied as written. The medians are 108 M, 154 M and 162 M, so max/min is 1.50, below 2, and the primary stands. The one-sidedness is not visible in that outcome. Both checks sit above the primary (+43 % and +50 %) and none below. An equal-weight mixture would give 139 M (88 to 217 M), +29 %. The two checks are also not independent of the primary or of each other, because they share the survival draw. Route C divides NVIDIA gaming revenue by price, but that revenue is billed to customers in China and Hong Kong, which include board factories that export. PREREG excludes cards made for export. Gaming revenue also includes console chips, which are out of scope. Route B applies the `diy` upgrade factor (1.1 to 1.6) to laptops, which cannot be upgraded. Smallest fix: report the 139 M mixture next to 108 M as a sensitivity, and state that the 2× threshold hides a one-sided gap.

**5. MAJOR — laptop GPUs and `shA`.** Laptops are 43.9 M of the 108 M in route A (41 %). The whole stream is `nb` = 20 to 38 M a year, held constant over 2013 to 2026. Its only source is K03, a news site's own estimate for one quarter, rated low. `shN` (.21) has no row. Laptops get the desktop half-life (mode 7). With a half-life of 5 for laptops, the T4 median falls from 108 M to 94 M (−12.5 %). `shA` (.22) rests only on K10, the Steam language share. That is users of one platform, not card purchases, and Chinese internet cafes are not on Steam. K10 is dated November 2026, after the 31 October as-of date. Smallest fix: give laptops their own half-life of 4 to 6 and widen `nb` and the share.

**6. MINOR — records versus constants.** Many numbers have no ledger row and no `INP` entry, so they are missing from the sensitivity and the interval. Examples:
- `aib` 2013 to 2018 (7.3 M of T4 survives, 7 %).
- `pc` 2013 to 2021 and 2025 to 2026.
- `gr` 2015 to 2022, and `pv` 2016 to 2022.
- The T2 FY19-20 term `2.9*2*.21*.7`, and `.19`.
- `.72` (gaming share of edge revenue in K19) and `3.0`.

PREREG section 4 requires a row or the word ASSUMPTION. Smallest fix: add the rows, or move these constants into `INP` with an A label.

**7. MINOR — networking in T2, `nv2`.** FY24 subtracts `net` after T1's share, which is already "networking out". If that share is ex-networking, the FY24 piece goes from 176 k to 413 k and T2 from 2,175 k to 2,420 k (+11 %). FY25 uses `net/2` with no stated reason. FY21 to 22 use `net` at .14. If networking was larger in those years (I would expect about a quarter, not sourced here), T2 falls about 3 %. Smallest fix: one definition of the share, and one `net` draw used the same way in every year.

**8. MINOR — mainland share missing from T2 to T4.** T1 is multiplied by `ml` (median 0.94). T2 uses NVIDIA "China including HK" revenue by billing location with no `ml`. OVERLAP rule 4 requires the split. Applying `ml` takes T2 from 2,175 k to 2,030 k (−6.7 %). The same omission applies to T3. Smallest fix: multiply T2 and T3 by `ml`.

**9. MINOR — tier overlap among domestic makers.** D030, D031, D039 and D045 (MetaX and Moore Threads inference boards) and K15 (Iluvatar, "training and inference together") feed T1's "four smaller makers" (170 to 420 k, "D rows") and T2 `oth` ("MetaX inference cards, Iluvatar"). Amendment 10 says each product line sits in one tier, but the code does not enforce it. Overlap is at most about 50 k, under 2.5 % of T2. D055 to D058 for Enflame are "T1/T2 mixed, split not given". All of Enflame (256 k) goes to T2 and none to T1. Smallest fix: assign each row to one tier.

**10. MINOR — missing assumption flag.** All T2 to T4 inputs are assumptions, and the sensitivities in `tiers.json` are all A. Section 4 requires the sentence "rests more on assumptions than on records". `tiers.py` does not compute the flag. Smallest fix: print `assumption_share_of_top_variance` for each tier.

**11. MINOR — T3 price per card, 0.8 k$ (A).** NVIDIA professional visualization revenue also includes mobile chips and software. A 1.5 k$ price would cut T3 from 4.0 M to 2.15 M (−47 %). The direction is unsigned, but the range 0.5 to 1.2 is not tested against K17. Smallest fix: widen the range to 0.5 to 2.

**VERDICT: stands with changes** (T1 headline untouched; T2 to T4 medians stand with changes)
