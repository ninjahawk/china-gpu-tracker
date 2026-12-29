# 10 Inference, workstation and gaming cards
Rules: PREREG amendments 10 and 11. Code: `src/tiers.py`, result `data/tiers.json`, first frozen run `data/frozen-v1.1/tiers.json`.

**Gaming cards, three routes**

| route | what it does | records | assumptions |
|---|---|---|---|
| boards and laptops shipped (used) | world shipments per year x China share x cards still working | K01 to K06 | China share 15 to 32 %, laptop GPUs 20 to 38 million a year, half of the desktop cards gone after 5 to 10 years, boards before 2019 and in 2021 |
| PCs sold in China | PCs per year x share with a discrete GPU | K07 to K09 | share 25 to 45 %, years before 2022 and after 2024 |
| NVIDIA revenue | gaming revenue x China share / revenue per GPU | K18, K19 | share 20 to 40 %, 130 to 240 USD per GPU |

The three medians are less than a factor 2 apart, so by the rule the first route stands. Both others are higher. The third one is likely too high: China's bill includes chips for laptops and boards that are built there and exported.
**Floor:** internet cafes and esports hotels alone had 11.36 million terminals at the end of 2025 (K16).

**Workstation cards.** NVIDIA's professional revenue times an assumed 12 to 30 % for China, divided by an assumed 500 to 2,000 USD per card.

**Inference cards.** For NVIDIA the money left in China's data-centre revenue after training chips and networking. A high training share means few inference cards in the same draw. Huawei publishes nothing on the Ascend 310.

**Board IDs.** `data/uuid_census_tiers.csv`: distinct boards in public GitHub posts written in Chinese. Such a post does not prove the place, and people who post are no random sample.

**Speed.** FP16 dense with FP32 accumulate, the basis on which the H100 figure stands (K20, K21). An RTX 4090 has 165 TFLOP/s on it.

**Cannot see.** What is really switched on. Cards bought used from abroad. Gaming cards that work in AI servers: they stay in this tier.
