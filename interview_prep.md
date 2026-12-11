# Interview preparation

**Charity Lovi · PLP Data Analytics**

Each answer has the same shape: a short **definition** (30 seconds), then **an example from my own work**. Practise saying them out loud. The examples are the part interviewers remember.

---

## Part 1 · Five technical questions

### 1. Explain a LEFT JOIN.
**Answer:** A LEFT JOIN keeps **every row from the left table** and adds matching columns from the right table. Where there is no match, the right-side columns are `NULL`. An INNER JOIN would drop those unmatched rows instead.

**When I use it:** when I must not lose records. In my capstone, `counties LEFT JOIN facilities` guarantees all 47 counties appear in the KPI table. A county with zero facilities would still show up, with a count of 0, instead of silently disappearing. In Assignment 3, a left join kept 7 transactions from an unknown agent (`AG099`) and labelled their county "Unknown" rather than dropping them.

**Watch out for:** a filter on the right table in the `WHERE` clause turns a LEFT JOIN back into an INNER JOIN. Put that condition in the `ON` clause instead. I did this in my capstone: `ON f.county_key = c.county_key AND f.is_care_facility = 1`.

### 2. How do you handle missing data?
**Answer:** I follow four steps:
1. **Measure it**: % missing per column, and whether it is random or concentrated in one group.
2. **Understand why**: blank, "N/A", or a fake value like 0.
3. **Choose a treatment that fits the reason**: drop the column if it is almost empty, impute (median for skewed numbers, mode or a rule for categories), or label it "Not recorded".
4. **Flag and log** every change so results can be checked.

**Example:** in my capstone health-facility data:
- `Service_names` was 100% empty, so I dropped it.
- 12 facilities had no level of care, so I imputed it from facility type and added a `keph_level_imputed` flag.
- 41 hospitals reported **0 beds**, which is impossible for a hospital. I treated that as *missing*, not zero, and said in the report that bed rates are slight under-estimates.

Every step is in a cleaning log.

### 3. Mean versus median: when do you use which?
**Answer:** The **mean** is the average and is pulled by extreme values. The **median** is the middle value and is robust to outliers. For skewed data (income, prices, transaction amounts, hospital size), the median better describes a *typical* case. I often report both: a big gap between them is itself a sign of skew.

**Example:** beds per hospital in Kenya had a **mean of 81 but a median of 40**. A few referral hospitals, such as Kenyatta National Hospital with 1,455 beds, pull the mean up. "A typical hospital has about 40 beds" is the honest summary. In Assignment 3, I imputed missing transaction amounts with the median for the same reason.

### 4. What does a p-value mean?
**Answer:** Suppose there were truly no effect (the null hypothesis). The p-value is the probability of seeing a result **at least as extreme** as the one observed. A small p-value (below 0.05) means the data would be surprising if there were no effect, so we reject the null.

It does **not** say how big or important the effect is, and it is not "the probability the hypothesis is true". So I always report an **effect size** too.

**Example:**
- In my PesaPap A/B test, the simplified onboarding screen lifted conversion from **10.5% to 13.8%**, with p = 0.005 and a 95% CI of +1.0 to +5.7 points. The lift is real *and* large enough to matter, so I recommended rollout.
- In my capstone, the chi-square test of ownership vs 24-hour opening gave **p = 0.26**, so I did not claim a difference. Cramér's V was 0.02, which is negligible.

### 5. Sales dropped suddenly. How would you investigate?
**Answer:** I'd work through five steps, from outside in:
1. **Is the drop real?** Check data first: a broken pipeline, missing days, a duplicate fix, a changed definition, a time-zone or late-loading issue.
2. **Size and timing.** How big is it, and when did it start? Is it a step or a slide? Compare with the same period last year to rule out seasonality.
3. **Segment it.** Break revenue into **orders × average order value**, then split by branch, channel, product, customer type and region. Usually one segment explains most of the drop.
4. **Look for causes in that segment.** Price changes, stock-outs, a competitor, a marketing campaign ending, a website or payment outage, an economic event.
5. **Recommend and monitor.** Propose a fix, define the KPI to watch, and set an alert.

**Example:** in Assignment 4 (Duka Electronics), company sales fell **19.3%** after an April peak. Segmenting by branch showed the drop came mainly from **Mombasa (-25.5%) and Nakuru (-26.5%)**, while Eldoret grew 49.9%. So the board needed a branch-level response, not a company-wide one.

---

## Part 2 · Two behavioural stories (STAR)

### Story 1: "Tell me about a time you found a problem in the data."
**Situation:** For my PLP capstone, I analysed Kenya's 8,932 health facilities to find under-served counties for the Ministry of Health.

**Task:** I had to rank all 47 counties fairly, so the input data had to be trustworthy before any analysis.

**Action:**
- I ran a structured six-dimension data-quality audit in Python: completeness, uniqueness, validity, consistency, accuracy and timeliness.
- It found a misspelt county ("ELEGEYO-MARAKWET") that would have silently dropped 102 facilities from the population join.
- It found 41 hospitals reporting 0 beds, and found that the list was from 2017.
- I fixed the spelling with a join key, treated the impossible zeros as missing, and logged all 21 cleaning steps.
- I also tested whether my ranking changed if I used different measures.

**Result:**
- The final ranking covered all 47 counties with no lost records.
- Five priority counties stayed on top under every method I tried, which made the recommendation defensible.
- I stated the 2017 limitation openly in the report instead of hiding it.

**Lesson:** checking the data before analysis saves you from confidently presenting wrong answers.

### Story 2: "Tell me about a time your analysis changed a decision."
**Situation:** In my PesaPap assignment, a payments start-up wanted to know whether a simplified onboarding screen should be rolled out, and how the business was growing.

**Task:** Give the growth team a clear, evidence-based recommendation.

**Action:**
- I validated the data in SQL first and found that **31% of transactions (KES 5.0M) were dated before the user had even signed up**. I excluded them through a clean view, so the growth figures were not inflated.
- I analysed the A/B test with a chi-square test and a confidence interval.
- I also noticed a slight 48/52 imbalance between test groups and flagged it.

**Result:**
- I recommended rolling out the new screen. It lifted conversion from 10.5% to 13.8% (+32% relative, p = 0.005), about 300 extra customers a year at current volume.
- I also recommended keeping a small holdout group for four weeks to confirm the lift, given the imbalance.

**Lesson:** a good recommendation includes both the decision and the caveat.

> *Tip:* also prepare one story from your work experience, for example building the drone/RTK/LiDAR workflow from scratch at Scarla Africa (a "starting something new" story) or the n8n AI-automation pipeline at IntelliVerse (a "solving a problem with a new tool" story). Use real numbers you can stand behind, such as hours saved, projects delivered or turnaround time.

---

## Quick-fire extras (one sentence each)
- **INNER vs LEFT JOIN:** inner keeps only matches; left keeps all rows from the left table.
- **WHERE vs HAVING:** WHERE filters rows before grouping; HAVING filters groups after `GROUP BY`.
- **Window function:** a calculation across related rows that keeps every row, e.g. `RANK() OVER (PARTITION BY region ORDER BY score)`.
- **Correlation vs causation:** study hours correlated with exam scores (r = 0.70), but that alone does not prove extra study causes higher scores; other factors may drive both.
- **Outliers:** find them (IQR, z-score, domain sense), decide whether they are errors or real, then flag rather than silently delete.
