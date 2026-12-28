# Overlap matrix
A chip leaves a trace at each stage of its life. Two records of different stages can be the same chip.
Stages: S0 made (wafer, HBM) -> S1 sold by the chip maker (NVIDIA revenue, prospectus) -> S2 crosses the border (customs) -> S3 server sold (Inspur, H3C, Lenovo) -> S4 bought (tender, capex) -> S5 installed (operator report, province EFLOPS, MW) -> S6 seen (paper, UUID, benchmark).
Cells: SAME = can be the same units, never add. PART = one contains part of the other, never add, may be used as floor or ceiling. DISJ = disjoint by construction, may be added.

| | S0 | S1 legal | S1x smuggled | S2 | S3 | S4 | S5 | S6 |
|---|---|---|---|---|---|---|---|---|
| S0 made | - | SAME | DISJ (foreign chips) | DISJ for domestic chips | SAME | SAME | SAME | SAME |
| S1 legal sale | SAME | by quarter DISJ, by chip DISJ | DISJ in principle; resale of legal stock abroad = PART | SAME | SAME | SAME | SAME | SAME |
| S1x smuggled | DISJ | DISJ | cases DISJ only if exhibit, date and route differ | PART (may be declared under another code, or not at all) | PART | PART | PART | PART |
| S2 customs | DISJ/SAME | SAME | PART | import and re-export via HK = SAME; mirror reports = SAME | SAME (servers imported vs chips imported: DISJ by code, but a chip exported to Taiwan or Mexico returns in a server = SAME) | SAME | SAME | SAME |
| S3 server sales | SAME | SAME | PART | SAME | OEM and its reseller = SAME | SAME | SAME | SAME |
| S4 purchases | SAME | SAME | PART | SAME | SAME | framework award and the orders under it = SAME; group and provincial branch = PART | SAME | SAME |
| S5 installed | SAME | SAME | PART | SAME | SAME | SAME | operator total, province total, national total = PART (nested) | SAME |
| S6 seen | SAME | SAME | PART | SAME | SAME | SAME | SAME | same UUID = SAME; different UUID = DISJ |

Rules that follow
1. ESTIMATE sums S1 legal (foreign) + S1x smuggled + S0/S1 (domestic), nothing else. S0 and S1 of a domestic chip are two routes to one number, never a sum.
2. DOCUMENTED is given per stage; only DISJ cells are added. Never across stages.
3. PROVEN: UUIDs are de-duplicated by string. P-b deliveries are added only if case, buyer and date differ. P-a and P-b are not added together.
4. Legal chips bought by Chinese firms but installed abroad: taken out of CN-M and put in CN-ABROAD. NVIDIA's "China (including Hong Kong)" revenue is by billing or by customer headquarters depending on the year: read the definition of each filing and note it in the row.
5. Chip moves from one owner to another (resale, leasing) do not create units.
6. A chip in a tender that failed, was cancelled or re-tendered counts once, at the last award.
7. US side: same rules. Hyperscaler capex, neocloud contracts and NVIDIA revenue are SAME. A US cloud's sites abroad are not in "US located".
