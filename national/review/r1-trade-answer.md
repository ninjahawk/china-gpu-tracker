1. **MAJOR, `src/estimate.py` line `smv=ln(...5.5,26,'A sized from R T01-T09')`.** The diverted value is a typed range, not a computation from `data/trade.csv`.
   - It cites T01–T09, which are the 2020–2022 baseline rows. The residual years are T10–T19.
   - I took the Taiwan, Malaysia and Mexico excess over a 2022 baseline for HS 8471.50 and 8471.80, with the 2025 Mexico row (T19) added. It is about 5, 19 and 24 B$ for 2023, 2024 and 2025, roughly 48 B$ in total.
   - Legal NVIDIA China sales (N01–N03) are about 24 B$ over the same period. At a 1.3–1.6 server markup that is 31–38 B$ of imports, so the residual is about 10–17 B$ for 2023–25 alone.
   - The median of 12 B$ therefore leaves nothing for the 10 months of 2026, which have no customs rows.
   - Effect: the line "NVIDIA, not sold under licence" (311 EF, 15 % of China EF) probably moves up 30–100 %. China EF moves about +6 to +12 %, still under 15 %.
   - Fix: add a table that computes the residual per year (imports minus baseline minus legal sales times markup), and cite T10–T19.

2. **MAJOR, T13–T19.** The "origin" field is not the shipper.
   - China records Taiwan-origin 8471.80 at 15.6 B$ for 2024 (T13).
   - Taiwan's own exports to China and Hong Kong in `trade.csv` for 8471.80 are 0.19 and 5.12 B$, a 2.9× gap.
   - China records Malaysia-origin 8471.50 at 1.93 B$ (T15). Malaysia reports 0.19 B$ to China and 0.17 B$ to Hong Kong, a gap of about 5–10×.
   - Hong Kong reports 11.5 B$ of 8471.80 and 4.2 B$ of 8471.50 exported to China in 2024. Hong Kong's exports are not a separate stream, but the gaps show that origin labels do not show the route.
   - Effect: the ledger notes for T rows say "Taiwan/Malaysia", which implies direct shipment. The row confidence "high for the value" holds, but the route claim is unsupported.
   - Fix: add a mirror-gap column and drop route language. Do not attribute the residual to a country.

3. **MAJOR, quantity fields (T13, T14, T17, T18).** Quantities cannot give GPU counts.
   - T13 has 796k units at 19.6 k$ each. Read as 8-GPU servers that would be 6.4 M GPUs, which is impossible. Read as trays, the value per unit is too low.
   - T18 has 31.7k units at 76 k$ each, which looks like rack-scale systems.
   - 8471.50 mixes PCs with servers. Vietnam's 22.7 M units at about 276 $ each in 2025 are PCs.
   - Effect: only value is usable, and the estimate divides value by a price. The price range of 35–75 k$ per GPU is not tied to a GPU count per unit.
   - Fix: say in the row that qty is unusable. Use a price range from E018, E033 and E034 (35, 52 and 83 k$ per GPU). The 75 k$ upper end is below E033.

4. **MAJOR, `C['H20']=(((17.108-nondc)*h20s+4.6+.06)...`.** The `+4.6` has no ledger row.
   - N11 describes 4.5 B$ as a charge for H20 that could not be shipped, and says it is not units in China. N12 gives a 4.0 B$ fall.
   - Adding it as China deliveries inflates H20 by about 4.6 / 15.7 = 29 %.
   - Effect: H20 falls from 1,308k to about 920k units and from 194 to about 137 EF. China units drop about 7 % and EF about 3 %.
   - Fix: remove `+4.6`, or add a ledger row for H20 sales actually delivered in Q1 FY26.

5. **MAJOR, `mc=ln('China model error',.80,1.45)` and amendment 7.** The same customs evidence is counted twice, and the factor is calibrated to the MIIT check.
   - The residual is already added as its own family (finding 1).
   - Amendment 7 justifies a median of 1.08 by "both the customs residual and the MIIT total say the sum misses something". PREREG §4 says checks are never added.
   - Effect: removing the factor lowers China EF by about 8 %. M1 widens from 7.5–18.1 to the no-factor 9.9–15.8, so the lower bound moves about 24 % and the upper about 14 %.
   - Fix: justify the factor without the customs residual and MIIT, or take the median to 1.0.

6. **MINOR, billing versus headquarters (N09, N07, `h2`).** The basis changes between years.
   - FY24 and FY25 are by billing location (N01, N02).
   - N09 says the Q3 FY27 "China" line is headquarters-based and includes a large OEM that sells worldwide.
   - N07's 2.4 B$ Hopper revenue is added to the H200 licences. Its basis is unstated, and the `cnm` share (0.1–0.8) is the only guard.
   - Effect: the H200 line is 34 EF, 1.6 % of China EF. The effect is small, but the series break is not recorded in the ledger as OVERLAP rule 4 requires.
   - Fix: add one row note per filing stating its basis. Treat the Q3 FY27 Hopper figure as an upper bound.

7. **MINOR, inputs without ledger rows.** Several revenue inputs have no row, and one row is mislabelled.
   - These inputs are 6.696, 10.613, 15.005, 47.525, 107.610, 111.027 and 162.361. Only 162.361 (N05) and 271.879 (N06) have rows.
   - The FY21–22 China share is labelled `R N03`, but N03 gives only FY23 (19 %) and FY24 (14 %).
   - Effect: the A100 family (74 EF, 3.5 %) rests on an unrecorded share.
   - Fix: add the rows, or label the inputs ASSUMPTION.

8. **MINOR, HS 8473.30 (parts).** It is in `trade.csv` but not in the ledger or the estimate.
   - China's 8473.30 imports were 28.8 B$ in 2025. The Vietnam share, 9.1 B$ of the 2025 total, is not explained.
   - Taiwan-origin 8473.30 fell (3.77 B$ in 2020 to 2.91 B$ in 2025). That gives no sign of a GPU-module channel.
   - Effect: unknown. The reader cannot tell whether GPU boards or baseboards were excluded on purpose.
   - Fix: add T rows for 8473.30 or state in `PREREG.md` why it is excluded.

9. **MINOR, `smp` price and valuation.** Declared customs values are likely understated for smuggled goods, but a lower declared value would raise unit counts. The ALLEGED rows E018, E033 and E034 give three different per-GPU prices (35, 52 and 83 k$). The range 35–75 k$ is a mixture of generations, and for the units counted the Blackwell price is probably higher.
   - Effect: a median of 51 k$ against 83 k$ for Blackwell units moves the line's units by up to 40 %. The line is about 4 % of China units.
   - Fix: split the family into Hopper and Blackwell, each with its own price.

VERDICT: stands with changes
