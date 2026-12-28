# Review log, national count
Three rounds by fresh reviewers that saw only the frozen files and a fixed text (`*-prompt.txt`, answers word for word in `*-answer.md`). All three: "stands with changes". They are AI reviewers of the same model family as the analyst, not human experts. A fourth round with a model from another maker was planned and **is missing**: the tool could not be reached on 28 December 2026.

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
