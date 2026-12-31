# Review log, national count
Three rounds by fresh reviewers that saw only the frozen files and a fixed text (`*-prompt.txt`, answers word for word in `*-answer.md`). All three: "stands with changes". They are automated reviewers, not human experts. A fourth, independent round was planned and **is missing**: the tool could not be reached on 28 December 2026, nor in two tries on 29 December 2026. A missing round is not a pass.

| round | finding | answer |
|---|---|---|
| 1 | size of the diverted family typed in, not computed | accepted, now computed from `data/trade.csv` |
| 1 | origin is not the route; quantities are no GPU counts | accepted: only value is used, methods/02 says so |
| 1, 2, 3 | H20 sales of 4.6 B USD have no row and may be the write-off | half right: the row was missing (now N14). The filing says "Sales of our H20 products were $4.6 billion", so the input stays |
| 1, 2, 3 | model-error median 1.08 for China leans on a check | accepted: median 1.00 for both countries |
| 1 | inputs without rows, parts code 8473.30 unused | rows N14 to N17 added. 8473.30 stays out because it mixes all computer parts; it is in the data file |
| 2, 3 | largest Chinese cluster was an assumption | accepted: only the cluster on record counts; the other case is shown apart |
| 2 | GB200 may mean two GPUs | rejected: the prospectus gives 210 MW for 110,000, or 1.9 kW each, which fits one GPU with its share of the rack (rows U057, U058) |
| 2, 3 | Ascend 2025 and 2026 too high | partly: the lower bound for the stated unit is wider. No cap at the US official's 200,000, given without a basis |
| 2, 3 | Broadcom quarter lies after the as-of date | rejected: that quarter ends 1 November 2026, one day later, and covers August to October |
| 2, 3 | scope of "4 million Hopper" | accepted: range widened downwards |
| 2 | networking inside the China lines | accepted |
| 2 | no Chinese training run in days | accepted: DeepSeek-V3 added |
| 3 | the sentence about training speed does not follow from the national ratio | accepted: two sentences now |
| 3 | US cluster rests on the owner's post | accepted: 25 % weight on the prospectus figure only |
| 3 | chips abroad counted as mainland | accepted: mainland share 85 to 100 % |
| 3 | no PROVEN-b row meets the rule; 46 boards have no place | accepted: PROVEN-b is zero, boards reported apart |
| 3 | the interval is mostly the hand-set error factor | true and stated; the run without the factor is in `data/estimate_nofactor.md` |

## Round 5, inference, workstation and gaming cards (29 December 2026)
One fresh automated reviewer, on the tag `freeze-v1.1`. Verdict: "stands with changes". Text and answer: `r5-tiers-prompt.txt`, `r5-tiers-answer.md`.

| finding | answer |
|---|---|
| intervals must be a factor 4 wide | rejected as a rule: that sentence covers the diverted family. The error factors were widened anyway, to 0.65 and 1.54 |
| gaming cards rated too fast | accepted. Checked with NVIDIA's own H100 article (row K20): same basis now, about half the speed |
| one total of all cards misleads | partly: the number of cards stays, because it is the question, with a plain sentence beside it. Their FLOP/s are no longer added up |
| both cross-checks lie above the route used | accepted: stated in ANSWER.md with the mixed value. The rule fixed beforehand keeps the first route |
| laptops live shorter | accepted: own life, 4 to 7.5 years |
| older years are typed in without rows | true: boards before 2019 and in 2021, PCs before 2022 and after 2024, and revenue before FY2024. They are assumptions and named in methods/10 |
| networking taken off wrongly | half: training share, networking and rest must add up to the whole, so it stays. FY2025 now uses the same share as the other years |
| mainland share missing | accepted for inference and workstation cards |
| small makers counted in two tiers | accepted: Iluvatar and MetaX stay in the training group |
| price range of workstation cards too narrow | accepted: 500 to 2,000 USD |

## Round 6, customs months of 2026 (31 December 2026)
One fresh automated reviewer, before the push. Verdict: "stands with changes". Text and answer: `r6-customs-prompt.txt`, `r6-customs-answer.md`. An outside reviewer (another company's model) was not reachable, so that round is still missing.

| finding | answer |
|---|---|
| Hong Kong check compared different months | accepted: same months, March 2025 named, "points lower" removed |
| the result implies a much faster flow in 2026, not said | accepted: stated in ANSWER.md and methods/02 as a result of the method |
| same AI share for 2026 weakly supported | partly: the share stays as fixed beforehand; a run with 0.6 times the share is shown (13.3 instead of 12.8) |
| share of the four origins too high | accepted: 0.40 to 0.70, mode 0.55 (amendment 15) |
| departure from the rule not said in ANSWER.md | accepted |
| six-year value outdated in methods/06 | accepted: marked as version 1.1 |
| "in use" does not settle stock or shipments | accepted: left open, row Y08 named |
| growth comparison mixes periods and scope | accepted: stated |
| 127,000 was said in December, used for October | partly: the low end leaves room; the effect is below rounding |
| no lag or own age for 2026 | accepted |
| cards that need no licence sit inside the excess | AMD's sales taken off; the rest named as a limit |
| small codes of 1.4 B above the 2025 value | noted, effect under 0.2 B |
| old label for H200 in REPORT.md | accepted |
