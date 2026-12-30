# Reorder Lab · Predicting repeat grocery purchases

[Compare weekly results](https://merogith.github.io/Portfolio/examples/reorder-lab/) · [Weekly counts](weekly.csv) · [Calculation](compare.py)

Each Monday, which 100 household and product pairs are most likely to result in a repeat purchase within seven days?

I compared two rankings on four weeks of historical grocery purchases. The model identified **32 more repeat purchases** than the frequency rule at the same weekly limit.

| Week starting in 2017 | Model hits | Frequency hits | Difference |
|---|---:|---:|---:|
| 27 Nov | 73 | 64 | +9 |
| 4 Dec | 65 | 60 | +5 |
| 11 Dec | 54 | 41 | +13 |
| 18 Dec | 79 | 74 | +5 |
| **Total out of 400** | **271** | **239** | **+32** |

## What counted as a hit

A household had to buy the exact item again in the following seven days. I used [Complete Journey grocery data](https://bradleyboehmke.github.io/completejourney/articles/completejourney.html) and counted multiple purchases of an item on one day as one buying occasion.

- **Eligibility.** A household had to buy the item on at least three days in the previous 84 days. I excluded items bought in the last two days and allowed one pick per household each week.
- **Frequency rule.** Rank by the number of buying days, using the most recent purchase to break ties.
- **Model.** I used Databricks and Spark SQL to build features from past receipts and trained a scikit-learn gradient boosting classifier on 12 earlier Mondays. Features included time since purchase, typical gaps between purchases and quantities. I kept the model fixed across all four test weeks.
- **Verification.** I compared a local replay with the Databricks weekly results and checked the model version against the decisions in the table. At 100 picks per week, precision was 67.75% for the model and 59.75% for the rule.

## How much does list size matter?

Run `python compare.py` with Python 3 to recalculate the comparison at seven list sizes. Each size uses the top entries from the same two rankings. These lists overlap, so adding them together would count predictions more than once.

Households can recur across weeks. This historical comparison estimates prediction quality. To measure whether reminders lead to extra purchases, I would randomly assign eligible households to receive a reminder or join a control group, then compare purchases across all assigned households.

The public example contains weekly counts only. No raw receipts, household histories or account access are needed.
