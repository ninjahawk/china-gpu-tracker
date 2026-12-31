# PREREG: China's AI chips, compute, and the US multiplier
Written 2026-12-28, committed before any data search. Changes after this commit go into the AMENDMENTS section with time and reason.

## 0. How blind this is
The analyst is a language model whose training data contains published estimates of this very number (Epoch AI, SemiAnalysis, CNAS and others). It cannot unlearn them. What can be controlled: no such estimate is opened before the freeze tag `freeze-v1`; every input to our number has a ledger row with a URL; SOURCES-OPENED.log shows the order with times; an estimate met by accident is logged with the word CONTAMINATION.

## 1. Date and places
- As-of date: **31 October 2026**, both countries (latest quarter end with filings expected on both sides). Later evidence is used only for what existed on that date.
- CN-M: chips physically in mainland China (headline). CN-HK: Hong Kong. CN-ABROAD: owned or leased long-term by Chinese-headquartered firms outside China. CN-RENT: hours rented from foreign clouds (not a stock; reported in words only unless a contract states units).
- "Chinese-controlled worldwide" = CN-M + CN-HK + CN-ABROAD. US = chips physically in the United States, whoever owns them. "US-controlled worldwide" is given beside it, as the partner of the second Chinese line.

## 2. Tiers (never added without conversion)
- T1 training-class: data-centre accelerator with HBM and TPP >= 2,000 (A100, A800, H100, H800, H20, H200, B200, B300, GB200/300; MI2xx/3xx; Gaudi 2/3; Ascend 910 family and 950 family; Kunlun P800; MLU590/690; TPU v4 and later; Trainium; others that meet the rule).
- T2 data-centre, other: no HBM or TPP < 2,000 (V100, T4, L4, L2, L20, A10, A30, P40; Ascend 310; MLU270/370; Hygon DCU if below the line; Kunlun 1/2 ...).
- T3 workstation cards. T4 consumer cards with >= 8 GB from the RTX 20 generation on.
The headline COUNT and the headline COMPUTE are T1. T2 to T4 are own lines, with their H100-equivalents.
Unit = one accelerator package as the vendor sells it (Ascend 910C with two dies = 1 unit; GB200 NVL72 = 72 units; TPU = 1 chip). Dies are noted.

## 3. Three counts, never mixed
1. PROVEN. P-a: unique hardware identifier (UUID, serial) in a public record that ties the board to a place or a Chinese operator. P-b: a stated number of units in an official act (court file, customs/seizure act, acceptance or award of a public tender, sworn filing) for a specific delivery. P-a and P-b are given apart. Offers, plans and press are not PROVEN. Awarded but not shown delivered = "awarded".
2. DOCUMENTED. Volumes stated by a seller, buyer or authority over its own business (annual report, prospectus, customs statistics, ministry), overlap-handled by the matrix below. Units derived by dividing money by price are DOCUMENTED-DERIVED and labelled.
3. ESTIMATE. Installed and working on the as-of date: median and 80 % interval (10th to 90th percentile) from a Monte Carlo.

### Which count each chip can reach
| chip | P-a | P-b | documented | estimate rests on |
|---|---|---|---|---|
| A100 A800 H100 H800 | yes, UUIDs in issues | court files, tenders | NVIDIA China revenue (money, not units) | revenue / price |
| H20 | UUIDs possible | tenders, NVIDIA filings (charge, sales) | NVIDIA quarterly sentences | filing / price |
| H200 after Jan 2026 rule changes | UUIDs possible (disguised names) | licences, filings if stated | NVIDIA quarterly sentences | filing plus smuggling |
| B200 B300 GB200 GB300 | UUIDs (90 B300 known) | court files | none expected, no legal sale | smuggling estimate, mostly assumption |
| AMD, Intel | hardly | hardly | filings: China revenue, MI308 charge | revenue / price |
| Ascend 910B/C, 950 | no public identifier known; may be ZERO | tenders | company statements, tenders | supply side (wafers, HBM) and buyers |
| Cambricon, Hygon, Moore Threads, Biren, Enflame, Kunlunxin, MetaX | expected ZERO | tenders | prospectuses, annual reports (sometimes units) | revenue / price or units sold |
| T-Head | ZERO expected | hardly | press | assumption |
| consumer, workstation | not useful | no | market reports | shipments x share |
A cell that turns out empty is reported as empty, not filled by inference.

## 4. Estimator
- Only **one level is ever added up: units entering the country (or made in it), by chip family.** Everything seen later in a chip's life (server sales, tenders, operator totals, provincial EFLOPS, megawatts, papers, UUIDs) is a CHECK on that sum and is never added to it.
- Each family has one PRIMARY estimator, named before it is computed (table above, last column). An independent second route is a CROSS-CHECK. If the medians differ by a factor above 2, the estimate becomes an equal-weight mixture of both routes; otherwise the primary stands. No other averaging.
- Uncertain inputs are lognormal or triangular with stated 10/90 points, each with a ledger row or the word ASSUMPTION. Shared inputs (exchange rate, retirement, price level) are drawn once per simulation, so errors correlate. 200,000 draws, fixed seed.
- Smuggled units are their own family, never hidden inside another. Interval at least a factor of 4 wide unless records pin it.
- Installed and working = cumulative units x survival. Survival = exp(-r x age); r 3 to 12 % a year (ASSUMPTION unless a source is found). Units delivered in the last quarter: 50 to 100 % installed.
- If over half of the final variance or of the median comes from ASSUMPTION inputs, ANSWER.md says "rests more on assumptions than on records".

## 5. Compute
- FLOP/s = vendor's dense FP16 (BF16) peak per unit. Sparse figures are never used. FP8, INT8 and FP4 only as labelled extras.
- H100e (TPP): FP16 x 16 / (H100 FP16 x 16), the plain ratio. H100e (bandwidth-aware): geometric mean of the FP16 ratio and the memory-bandwidth ratio. Memory bandwidth alone is shown as the extreme.
- Official "EFLOPS" are copied only together with their stated precision and scope; if either is missing, the row is marked "precision not stated" and used for nothing but a rough upper check.

## 6. Multiplier
- M1 = US FP16 in T1 / CN-M FP16 in T1, same date, same code. M1w = US-controlled / Chinese-controlled worldwide.
- M2 = FP16 of the largest single cluster usable for one run, US / China. A cluster counts if a first-hand source (operator, vendor, filing, permit) says it is operating; one network domain or one site. Announced capacity does not count.
- Headline sentence: "The US could train the same model about N times faster", N = median, with its 80 % interval, first without corrections. Corrections (utilisation, software, interconnect, share available for training, power) in their own table, each with source or "assumption".
- Days: Llama 3.1 405B with the training FLOPs its paper states, and one Chinese run with stated GPU-hours. days = FLOPs / (units x FP16 x utilisation x 86,400).

## 7. US side, same method
Supply by family entering the US: NVIDIA data-centre revenue by period and geography (10-K/10-Q) x share compute x US-located share / price; AMD the same; Google TPU, AWS Trainium, Microsoft Maia, Meta MTIA from filings of the operator and of the design partner (Broadcom, Marvell), first-hand unit statements. Checks: hyperscaler capital spending, stated fleets, site power. Same survival rate draw as China. No published national total before the freeze.

## 8. What would change our mind
- Buyer-side totals (operators plus clouds plus provinces, FP16 only, de-duplicated) above the supply-side 90th percentile: the supply side misses a channel; the estimate is reopened.
- Trade records show accelerator-class imports in quarters when filings show no legal sale, above the smuggling 90th percentile: smuggling raised.
- Stated power of all known AI sites below what the 10th percentile needs: lowered.
- Capture-recapture: only used if a sample comes from one defined pool. Public issue trackers are not a random draw; no national extrapolation from them.

## 9. Blinding and freeze
Order: stage 2 and 3 fill the ledger, `src/estimate.py` gives A, B, C, tag `freeze-v1`. Only then method 11 (published estimates) is opened, the difference explained, and nothing in the frozen inputs is changed because of it. A correction of a plain error found that way is allowed only with its own CHANGELOG line and both numbers kept.

## AMENDMENTS
2026-12-28 15:45 (US Eastern), all written before the first total was computed.
1. New count type ALLEGED: units or money stated in an indictment or complaint without plea or verdict. Not PROVEN, never added to it. PROVEN-b keeps pleas, seizures and deliveries stated in exchange filings.
2. Ascend primary route changed from "supply side (wafers, HBM)" to Huawei's own stated shipments and deployed sets, because wafer records were not reached in run 1. Years without a statement are ASSUMPTION.
3. The trigger in section 8 (accelerator-class imports beyond legal sales) fired in customs data for 2023-2025. The smuggled family is therefore sized from the customs value that legal sales do not explain, times an ASSUMED share that is AI accelerators.
4. UUID method: boards of models sold only into China (A800, H800, H20) count as P-a "China-market board"; the place is not shown by the UUID. UUIDs are stored as hashes.
5. MIIT's national "intelligent computing" total is an official figure (method 6), used as a CHECK, not an input. It was seen before the first total was computed.
6. Contamination: search summaries showed market-research totals (IDC, SMM, TechInsights) and Epoch AI site figures. Logged with time in SOURCES-OPENED.log, not used.
7. 2026-12-28 15:55, after the first run of src/estimate.py and before the freeze. First run: mainland 5.06 M T1 units (4.58 to 5.65), 1,926 EFLOP/s FP16 (1,640 to 2,382), M1 12.7 (9.9 to 15.8). Two faults: (a) MIIT's 2,592 EFLOP/s for end of September lies above our 90th percentile, which section 8 says reopens the estimate; (b) an 80 % interval of +/- 11 % is not credible when over 80 % of the variance comes from assumptions drawn independently. Change: one shared model-error factor per country, drawn once per simulation, that stands for channels and biases no input covers. China lognormal 10/90 at 0.80 and 1.45 (median 1.08: both the customs residual and the MIIT total say the sum misses something); United States 0.80 and 1.25 (median 1.00). Both ASSUMPTION. The run without the factor stays in data/estimate_nofactor.md. MIIT's scope is not published in detail (it may include inference cards and other T2 hardware), so it is not matched.
8. 2026-12-28, after the freeze and after review rounds 1 and 2 (review/REVIEW-LOG.md); published estimates had been opened by then, so the frozen run is kept in data/frozen-v1 and both numbers are reported. Changes: the diverted family is now computed from the customs table (import value from Taiwan, Malaysia, Mexico and the US under 8471.50 and 8471.80, above the 2020-2022 mean, less legal sales, times an assumed AI share); the China model-error factor goes back to median 1.00 because the customs residual is already its own family and MIIT may only be a check; M2 uses only the Chinese cluster that a record states; networking taken out of the China lines; the unit of Huawei's "over a million" may be smaller than a package; Hopper scope wider.
9. 2026-12-28, after review round 3. The multiplier sentence is split: the national ratio M1 is a ratio of hardware, and only M2 speaks about one training run. The US cluster gets a 25 % chance that only the 220,000 GPUs of the June prospectus run. A mainland share (85 to 100 %) is applied to China-booked and Chinese-made chips. No row meets the PROVEN-b rule (a stated number of units delivered to China), so PROVEN-b is reported as zero. UUID boards without a stated place are reported apart from boards with one.
10. 2026-12-29, before any search for the other tiers and before any total of them. Scope: GPUs and AI cards of every size on the mainland, as of 31 October 2026.
   - **T2 inference cards.** Data-centre cards that are not T1: NVIDIA P4, P40, P100, V100, T4, A2, A10, A16, A30, L2, L4, L20, L40, L40S and server RTX PRO; Ascend 310 cards; Cambricon MLU100 to MLU370; Kunlun 1 and 2; Enflame; inference boards of MetaX, Moore Threads and Iluvatar. V100 is T2 by name although its HBM and speed sit at the T1 line. Small edge modules (Cambricon MLU220 and the like) are named apart and not in the total.
   - **T3 workstation cards.** NVIDIA Quadro, RTX A, RTX Ada and RTX PRO for workstations, desktop and mobile; AMD Radeon Pro.
   - **T4 gaming cards.** Every discrete consumer GPU, desktop board or laptop chip, of any memory size, still working. This replaces the "8 GB and RTX 20 or later" line of section 2, because the question is "of any size". Mining cards and cards in internet cafes count here.
   - **Left out.** Graphics inside a processor (integrated graphics), phones, tablets, consoles, cars, network chips, and cards made in China for export. Devices in Hong Kong are out as far as the source splits them.
   - **No overlap with T1.** T2 of NVIDIA is the rest of the same China data-centre revenue after the T1 share and networking, in the same draw, so a high T1 share means a low T2. Domestic makers: each product line sits in one tier. A gaming card that works in a server stays T4. RTX 4090-class cards are T4 also when they were diverted. Customs units (8471.80) are a check only and never added.
   - **Primary estimators.** T2: money / price for NVIDIA, units sold for Chinese makers. T3: NVIDIA professional revenue x China share / price. T4: yearly unit shipments of discrete GPUs x China share x survival. **Cross-check** for T4: PCs shipped in China x share with a discrete GPU, and NVIDIA gaming revenue x China share / price. Section 4 applies: medians more than a factor 2 apart become an equal-weight mixture.
   - **Working life.** Survival of T4 and T3 is a logistic curve in age: half are gone at 5 to 10 years (mode 7), ASSUMPTION unless a source is found. T2: half gone at 5 to 9 years (mode 6.5), ASSUMPTION.
   - **Error factor.** Each new tier gets its own factor, lognormal with median 1.00 and 10/90 at 0.75 and 1.33, ASSUMPTION, because version 1 showed that independent draws alone give intervals that are too narrow.
   - **Proven** for these tiers: distinct board UUIDs of such models in public posts written in Chinese. The place is not shown.
   - **Order.** Published totals of GPUs or installed computing power in China stay closed until the tag `freeze-v1.1`. Yearly market shipments (boards, laptops, PCs) are inputs and allowed.
   - **Multiplier.** It stays on T1. T2 to T4 are shown with their FP16 FLOP/s but are not training capacity.
11. 2026-12-29, after the tag `freeze-v1.1` and review round 5, before any published total for these tiers was opened. The frozen values stay in data/frozen-v1.1. Changes: gaming and workstation speeds are put on the basis of the H100 figure (FP16 with FP32 accumulate, half of the FP16-accumulate peak) and weighted towards old and small cards; laptops get their own, shorter life; T2 and T3 get the mainland share of T1; error factors widen to 0.65 and 1.54; Iluvatar and MetaX inference boards stay in the T1 group of small makers, so they are not counted twice; the FLOP/s of the tiers are not added up. Both cross-checks of T4 lie above the primary route. The factor 2 rule keeps the primary; the mixture is shown beside it.
12. 2026-12-31, before any search of this session (version 1.2). What each finding may change:
   - **Ministry's count.** M01 stays a check. If a page shows what the figure counts (cards, precision, stock or shipments, retirement), our estimate is recomputed on that basis and compared; the training count is not moved towards it. Operator and province figures are nested inside the national one (OVERLAP, S5) and are never added to it or to each other.
   - **Customs.** The new series may change one input only: the customs residual behind the diverted family. Fixed now: the residual for a period without data stays as it is; if months of 2026 become available, the assumed value for January to October 2026 (0.8 to 7 B USD) is replaced by the same arithmetic as for 2023 to 2025 (value from the same origins and codes, above the 2020-2022 monthly mean, less legal sales, times the same assumed AI share). Eight-digit codes replace the six-digit ones only if they split AI hardware better, judged by value per unit, and both results are shown. Mirror data of exporters are a check, not an input.
   - **Filings.** New reports replace the assumption for the same maker and period, nothing else.
   - A finding that changes nothing is reported as that. Headlines before and after stand in CHANGELOG.md.
13. 2026-12-31, after the customs bulletin was read and before the estimate was run with it. What had been seen when this was written: the tables themselves and a rough hand calculation, which says the new value is higher than the assumption it replaces (about 10 instead of 2.4 B USD at the median). Amendment 12 asked for the same origins and codes. China's monthly bulletin gives the same codes for January to October 2026, but for all origins together. We read amendment 12 as asking for the replacement, because an assumption without data is worse, and we say openly that it is not an exact fit. The arithmetic, fixed here:
   - 8471.50 is the bulletin's line "central processing units" (equal to Comtrade's 8471.50 within 1 % in 2022 to 2025). 8471.80 is the bulletin's total for computers and parts less its four named lines, less 1.0 to 1.8 B USD a year (mode 1.4) for the small codes left in that rest; in 2022 to 2025 that difference was 1.2 to 1.8.
   - Share of Taiwan, Malaysia, Mexico and the US in both codes: 0.50 to 0.72, mode 0.65, ASSUMPTION (Comtrade: 0.69 in 2024, 0.65 in 2025).
   - Less ten twelfths of the 2020-2022 yearly mean, less licensed H200 sales of 2026 inside the mainland at the same customs mark-up, times the same draw of the assumed AI share.
   - The result with the old assumption is shown next to the new one. Hong Kong's export records are the check. Memory prices rose strongly in 2026, so the same AI share may be too high for 2026; that is stated as a limit and not corrected by hand.
14. 2026-12-31, before the run that uses it. The US Commerce Secretary said under oath on 17 December 2026 that about 127,000 H200 were sold to China under licence ("just under 130,000" at another point). This count replaces NVIDIA's money divided by an assumed price: 100,000 to 135,000, mode 127,000 (the low end leaves room for chips delivered after 31 October). The assumed share inside the mainland stays. It is a spoken round total and names no single delivery, so it is DOCUMENTED and not PROVEN-b. Version 1.1 had missed it.
15. 2026-12-31, after review round 6 and before the run that uses it. The share of the four origins in 2026 is widened and lowered to 0.40 to 0.70, mode 0.55 (it was 0.50 to 0.72, mode 0.65), because imports from Vietnam under HS chapter 84 tripled in 2026 and Vietnam already held a large part of 8471.50 in 2025. AMD's licensed 2026 sales are taken off as well. The 2026 part gets its own age and the same installation lag as the licensed H200. A run with 0.6 times the assumed AI share for 2026 is shown beside the result, because memory prices rose; the headline does not use it. Using the 2026 data at all departs from the letter of amendment 12 (same origins and codes), and the direction was known when we decided it; the result with the old assumption stays beside the headline.
