# 01 Board identities
**Sources.** Public GitHub issues, pull requests and code (`src/uuid_census.py`, 35 queries, list in `data/uuid_census_queries.json`), plus the B300 census at the top of this repository.
**Idea.** The A800, H800 and H20 were made for China only. A UUID printed under one of these names is one physical board made for that market.
**Result, training chips.** 46 distinct boards of China-only models: 30 H20, 12 A800, 4 H800, from 18 posts. With the earlier census (90 B300, 13 H200 under China-market names): **149 distinct boards**. 48 of them are placed in mainland China by a site name.
**Cannot see.** Where a board stands. How many exist: people who post logs are no random sample, so there is no capture-recapture to a national number. Not searched yet: Gitee, ModelScope, GitLab, Hugging Face, npu-smi output (Ascend prints no public unique ID in the logs seen).

**Result, other cards (29 December 2026).** 33 queries for the output format of nvidia-smi with Chinese words gave 19 boards in Chinese posts: 4 inference, 1 workstation, 14 gaming (`data/uuid_census_tiers.csv`). Virtual slices of cards are left out. The posts do not show the place.
