# Changelog
Headlines stay here for good. Values are 10 % / median / 90 %.

## 31 December 2026, version 1.2
**China has about 4.7 million training chips, not 4.6 million, and their computing power is about 6 % higher than we said.**
**The US lead is about 13 times (8 to 20), not 14 times (9 to 21).**
- Before: 4,640 thousand training chips; 1,794 EFLOP/s; US / China 8.6 / 13.6 / 21.4. After: thousand 3,328 / 4,718 / 6,684; EFLOP/s 1,302 / 1,902 / 2,792; US / China 8.0 / 12.8 / 20.3. Largest single cluster unchanged at 45.
- Why: China's own monthly customs bulletin has 2026. It replaces an assumption about AI hardware bought outside licences in January to October 2026: 4.2 / 7.9 / 12.6 billion USD instead of 0.8 / 2.4 / 7. With the old assumption the lead is 13.6 times.
- This departs from the rule fixed beforehand, and was decided after seeing the data: the bulletin does not split our codes by origin, so the share of the four origins is a new assumption (PREREG amendments 12, 13 and 15).
- First run before review round 6: 4,742 thousand and 12.6 times. The review lowered the share of the four origins.
- Licensed H200: about 127,000 sold to China, stated under oath by the US Commerce Secretary on 17 December. Version 1.1 had missed it. It replaces money divided by price and changes little.
- **Correction.** Version 1.1 said the ministry's figure was probably a sum of six years of shipments and that this explained about half of the gap. The ministry's institute calls the figure capacity in use. We withdraw that explanation; how the figure is added up is open. Counting training and inference in use, the gap is about 25 %.
- New: the ministry's figure by region, for Hebei, the national hubs and the three operators. No table for all provinces, and no page that says how the figure is added up.
- Not reached: eight-digit customs codes, codes by province, Taiwan's monthly data.
- Filings from 15 to 31 December: no new unit or revenue numbers for 2026. Moore Threads (29 December) and Hygon (15 December) announced new chips without sales yet. Two older Biren rows added. Ledger: 302 rows. One new automated review round; the outside round is still missing.

## 29 December 2026, version 1.1
- Before: 4.6 million training chips, US lead 14 times (9 to 21), no number for other cards.
- After: both unchanged. New: all GPUs and AI cards of every size on the mainland, thousand: 70,693 / 108,260 / 168,280.
- Of these, thousand: inference 1,062 / 1,818 / 3,178; workstation 1,517 / 2,825 / 5,288; gaming 60,883 / 98,262 / 158,076.
- First frozen run of the new tiers (tag freeze-v1.1), before review: inference 1,428 / 2,175 / 3,393; workstation 2,570 / 4,028 / 6,300; gaming 73,948 / 107,741 / 156,028; all 85,046 / 119,193 / 167,728.
- Found how the ministry's research institute calculates national AI computing power. On that basis our middle value is 2,174 EFLOP/s, and the gap to the ministry's 2,592 falls from 44 % to about 19 %.
- 19 more boards by hardware ID, in posts written in Chinese. Ledger: 280 rows.

## 28 December 2026, version 1
- Mainland, training-class chips, thousand: 3,273.4 / 4,640.2 / 6,565.1
- EFLOP/s FP16: 1,237.1 / 1,794.1 / 2,606.7
- US / China, all hardware: 8.6 / 13.6 / 21.4; largest single cluster on record: 15.6 / 44.5 / 74.2
- Changed after three review rounds: see PREREG amendments 8 and 9 and review/REVIEW-LOG.md.

## 28 December 2026, frozen first run (tag freeze-v1)
- Mainland, thousand: 3,989.6 / 5,460.3 / 7,489.8
- EFLOP/s FP16: 1,483.3 / 2,096.4 / 3,011.7
- US / China, all hardware: 7.5 / 11.7 / 18.1; largest single cluster: 12.9 / 31.5 / 57.0 (used an unrecorded cluster, since dropped)
