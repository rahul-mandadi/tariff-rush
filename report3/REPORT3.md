# Will a Country Regain Its Share of U.S. Imports After a Duty?

**Authors.** Rahul Reddy Mandadi and Raunaksingh Khalsa

**Sponsor and stakeholders.** We had no external sponsor. We designed the study for importers, supply risk analysts and trade credit insurers who monitor many products at once.

**GitHub.** https://github.com/rahul-mandadi/tariff-rush

## Abstract

Approving a new supplier can take months. When imports from one country fall after a new duty, a buyer has to decide how long to wait before looking elsewhere. Some countries regain their share within months. Others are still well below their earlier share a year and a half later. We matched 502 U.S. trade cases to 15.9 million monthly import records and followed each country relative to other suppliers of the same product. In 57 percent of the 380 cases we could classify, the country's share fell and had not recovered by month 18. We then tested whether an analyst could spot those lasting declines four months into a duty. Using only information available at the time, we reconstructed 44 monthly lists and ranked the declines by their estimated chance of lasting. Reviewing the top fifth of each list meant about 187 reviews. The model would have identified about 154 lasting declines, roughly 22 more than the 132 found by starting with the largest drops.

## 1. Introduction

In January 2025, a U.S. coatings manufacturer buying epoxy resin from Taiwan had just two months of import data since the duty began. The U.S. started collecting the duty in September, and the latest figures covered November. Taiwan's share of U.S. imports of that resin had fallen from 10.3 percent before the duty to about 4.4 percent.

A buyer could check recent deliveries and call the supplier about upcoming orders. Finding another source would take longer. For a coatings manufacturer, even a slightly different resin blend might need testing. Across several industries, buyers told the U.S. International Trade Commission (ITC) that qualifying a new supplier took anywhere from a few days to 18 months [1, 2, 3, 4]. Some companies start early. Floor & Decor had already begun shifting its tile purchases away from China when duties on Chinese ceramic tile took effect [5].

We studied two kinds of duties that apply to specific products from particular countries. An **antidumping duty** applies when goods sell in the U.S. below their fair value. A **countervailing duty** offsets a foreign government subsidy. Importers begin paying deposits after a preliminary decision. The ITC then considers whether the imports harmed or threatened U.S. producers. Its decision helps determine whether the duty stays in place.

For each duty, we counted U.S. imports of the named products from the named country in the 12 months before the duty began. Grouped by the year each duty began, these totals averaged about $17 billion a year from 2016 through 2025. We excluded 14 cases from one unusually broad aluminum investigation in 2024. Even so, the estimate is an upper bound because some product codes also cover goods exempt from the duty.

Past studies found that imports from countries named in antidumping cases fell by roughly 30 to 50 percent on average [6], that trading relationships ended sooner [7] and that trade slowed even during investigations [8]. Research on broader tariffs also shows how much can disappear in averages across products [9, 10, 11, 12].

Even within a single product, countries followed different paths. After the November 2020 mattress duties, Indonesia regained its earlier share while Vietnam, Thailand and Cambodia remained well below theirs (Fig. 1).

[[FIG:1|slides/fig/f6_mattresses.png|U.S. mattress imports (code 9404.29.90) after the November 2020 preliminary duties. Each line tracks a country's three-month average share. A value of 100 means the country has regained its pre-duty share. The labels give the preliminary duty rates.|68]]

A company can see its own orders, but an analyst monitoring suppliers across industries may see dozens of declines in the national data at once. In January 2025 there were 36, including Taiwanese resin. If the analyst had time to investigate seven, would it make sense to start with the seven largest drops?

We looked at how imports changed after a duty and whether the affected countries eventually regained their earlier share. We then used the data available four months into a duty to predict whether each country would recover by month 18. We ranked declines by the estimated chance that they would last.

## 2. Methods

### 2.1 How we defined recovery

If U.S. demand for resin falls, imports from Taiwan could fall even if buyers keep sourcing the same proportion from Taiwan. We therefore tracked the country's **share** of the value of imports from the suppliers in our comparison. We averaged that share over months 18 to 13 before the duty to get a **pre-duty level**. Starting this far back reduces the chance that buyers had already reacted to the investigation.

We used three-month averages to smooth out unusually large or small shipments. A decline counted if the share fell below 80 percent of its pre-duty level within six months of the duty. For example, a country starting at 10 percent would have to fall below 8 percent. To count as recovered, its share had to reach or exceed the original 10 percent for three consecutive months by month 18. That deadline covers the longest approval time buyers reported. Section 3.2 shows how changing the decline threshold affected our results.

### 2.2 Matching duty notices to import records

We used 15.9 million U.S. Census Bureau records from January 2015 through August 2026 [13]. Each row gives the value and quantity imported from one country for one product in one month. The eight-digit product code let us follow the same product across countries and over time (Table 1).

**Table 1.** Three Census records for epoxy resins (3907.30.00). U.S. imports from Taiwan fell in both value and weight between November 2023 and November 2024.

| Country | Month | Import value (USD) | Quantity (kg) |
| --- | --- | ---: | ---: |
| Taiwan | November 2023 | 2,543,633 | 1,136,243 |
| Taiwan | November 2024 | 1,484,228 | 629,098 |
| South Korea | November 2024 | 15,386,098 | 4,606,170 |

Of 10,730 Federal Register notices [14], 687 announced new duties. We extracted product codes and combined notices about the same country in the same investigation. That gave us 502 **cases**, of which 381 had both comparison suppliers and 18 months of follow-up (Fig. A1). A case can cover several products. On the monthly lists, each **entry** represents one country and one product with a decline still visible in the latest published data.

### 2.3 Comparing suppliers of the same product

To measure the change in import value, we compared the country named in each case with other countries selling the same product in the same month. We excluded suppliers facing a new duty on that product around the same time. We measured how the gap changed relative to months 18 to 13 before the duty and repeated the analysis two years earlier to see whether similar declines appeared before the investigation.

Demand for resin can fall across the U.S., and some countries usually sell more resin than others. We adjusted for both. In statistical terms, these adjustments are product-by-month and product-by-country fixed effects. We used Poisson pseudo-maximum-likelihood regression (PPML) [15] to include months with no imports. We grouped cases by investigation when estimating uncertainty.

### 2.4 Predicting which declines would last

By month 4, Census has usually published two months of trade after the duty. We tried ranking the declines a month earlier, when the data told us less. The ranking improved from month 3 to month 4 and changed little through month 8.

For each test year we trained a model on older cases, using observations from months 3 through 14. Its 23 inputs included the country's earlier market share and trend, the duty rate and the latest published share (Table A5).

Logistic regression gives each input a weight. Gradient boosting builds a series of small decision trees, each learning from earlier errors. For example, it can learn that once a drop is large, a further drop tells us little more. We used boosting. With only a few hundred training cases, we limited the trees to two levels and selected the number of trees on older cases (Table A6). We compared the rankings by pairing a lasting decline with one that recovered. Boosting ranked the lasting decline higher in 79.5 percent of pairs, compared with 75.3 percent for logistic regression. This measure, called AUC, rose from 0.730 at month 3 to 0.795 at month 4 for boosting.

### 2.5 Reconstructing the monthly decisions

From June 2020 through June 2025, 44 months had eligible declines. The lists contained 936 entries from 198 cases. For each year, we trained only on cases whose outcomes were public before January and ranked each month's entries using information available then.

We assumed an analyst could review a fifth of each list, roughly seven of the 36 entries in January 2025. We also tried budgets from 5 to 50 percent. We compared the model with a random order and a rule that starts with the largest percentage drop from each country's own pre-duty share. We measured **precision**, the fraction of reviewed entries that turned out to be lasting declines, and **recall**, the fraction of all lasting declines the analyst found. We estimated 90 percent intervals by resampling the 66 investigations 1,000 times, keeping related cases together.

## 3. Results

### 3.1 Import values fell most where the duty stayed in place

In the 326 cases where the duty stayed, imports from the named country fell about 31 percent relative to other suppliers over the next 18 months, compared with their pre-duty positions. The gap reached 37 percent in the final six months (Fig. 2). We saw no average decline in the 45 cases where the ITC found no injury. When we moved the comparison two years earlier, we saw a relative increase of about 6 percent.

[[FIG:2|slides/fig/f5_aftermath.png|Change in import value relative to other suppliers, measured from the pre-duty period. The shaded band gives the 95 percent interval for cases where the duty stayed. The dashed line repeats the comparison two years earlier.|74]]

Across all 381 cases, the estimated relative decline was about 17 percent, with considerable uncertainty. The ITC considers import trends in its decisions, so the two groups may already have differed before the ruling. We cannot tell how much of the decline the duty itself caused.

### 3.2 How often countries regained their share

We could classify 380 cases. In 57 percent, the country's share fell and had not recovered by month 18 (Table 2). Only 21 percent followed that pattern when we started two years earlier. Where the duty stayed, the figure was 60 percent. Lowering the threshold for a decline from 20 to 10 percent raised the overall estimate to 60 percent. Raising it to 30 percent reduced the estimate to 54 percent.

**Table 2.** Outcomes over 18 months. Earlier records were available for 277 cases. The last row is a subset of the row above it.

| Outcome | Duty date (380 cases) | Two years earlier (277 cases) |
| --- | ---: | ---: |
| No decline | 26% | 50% |
| Declined and recovered | 17% | 29% |
| Declined without recovering | 57% | 21% |
| Of all cases, lasting decline with no imports in months 13 to 18 | 16% | 3% |

### 3.3 About 22 more lasting declines in the same 187 reviews

Across the 44 monthly lists, an analyst checking the top fifth would have found about 154 lasting declines using the model and 132 by starting with the largest drops. Precision was 82 percent versus 70 percent, a difference of 12 percentage points (90 percent interval, 3.9 to 15.7). Random selection averaged 62 percent (Fig. 3). Table 2 includes countries whose share never fell. The monthly lists include only countries whose share had already dropped.

With that budget the model reached 26 percent of all lasting declines, compared with 23 percent for the largest drops. Even a perfect ranking could reach only about 32 percent because so many entries on these lists were lasting declines.

[[FIG:3|slides/fig/t7_review_result.png|Precision across 44 monthly lists. The vertical line marks the assumed review budget of 20 percent. At each budget shown, the 90 percent interval for the model's lead over the largest drops was above zero when assessed separately.|65]]

The model led across the budgets we tested (Table A1) and at months 6 and 8. One aluminum investigation accounted for about half the entries. Excluding it raised precision to 89 percent for the model and 77 percent for the largest drops.

### 3.4 Why Taiwan made the January list

Taiwan's share was falling even before the duty. In January 2025, Taiwan ranked 20th by size of decline but second under the model. Only the model put it in the top seven (Table A4). By March 2026, Taiwan's share was just 26 percent of its pre-duty level (Fig. 4). Both rankings found about as many lasting declines that month, though they flagged different suppliers.

[[FIG:4|slides/fig/f3_taiwan.png|Taiwan's share of U.S. epoxy resin imports (3907.30.00). In January 2025, the latest available share was 42 percent of its pre-duty level. The dashed line shows what happened afterward.|57]]

## 4. Discussion

### 4.1 What an analyst could do with the list

We would start by asking the buyer whether deliveries from Taiwan had slowed or orders had moved elsewhere. A national decline could reflect decisions by a few large customers while the buyer's own shipments continued on schedule. For a firm with only a handful of suppliers, it may be easier to call them all. The ranking is most useful when an analyst has more declines to investigate than time to follow up.

All four models performed about equally well. Precision ranged from 81 to 84 percent (Table A2). What mattered more was the information we gave it, especially the latest trade figures alongside the country's history and the details of the case. Adding the latest share raised precision from 70.5 to 82.8 percent. Adding the rest of the recent trading history brought it to 82.3 percent (Table A3).

### 4.2 Limits of the evidence

The model overestimated the probability of a lasting decline by 6.5 percentage points on average. Adjusting the probabilities using earlier years reduced the gap to 3.4 points without changing the rankings. We also chose the model, month 4 and the review budget after examining the test years, so 82 percent may be optimistic.

Import records cannot tell us how much business went to U.S. producers or whether goods reached the U.S. through another country. We also have no company records showing whether a review would have prevented a shortage.

### 4.3 Testing the ranking on new data

On November 15, 2026, we saved rankings for 197 entries. Census had already published outcomes for 13, so we excluded them. That left 184 entries across 11 monthly lists. So far, only the August 2025 list has complete results. Of its 37 entries, every decline in the model's top fifth lasted, compared with 69 percent of those selected by size. Ten lists remain to be evaluated through 2027.

## 5. Conclusion

At month 4, we found about 22 more lasting declines in 187 reviews than we would have found by checking the largest drops first. Our next step would be to try the list with an importer and record how often a call uncovers a delivery problem the buyer had missed.

We originally wanted to know whether buyers stocked up before tariffs. We later tested whether recent import growth predicted buying surges around the 2018 tariff proposals. The rule worked about as well a year earlier, so we couldn't tell why imports rose. With import share, we could follow each country month by month and see whether it recovered.

## 6. References

[1] U.S. International Trade Commission (2024). *Aluminum Extrusions from China, Colombia, ... and Vietnam* (Final). Publication 5560, pp. II-32 to II-33.

[2] U.S. International Trade Commission (2024). *Tin Mill Products from Canada, China, Germany, and South Korea* (Final). Publication 5492, p. II-47.

[3] U.S. International Trade Commission (2022). *Steel Nails from India, Oman, Sri Lanka, and Turkey* (Final). Publication 5370, p. II-22.

[4] U.S. International Trade Commission (2024). *Epoxy Resins from China, India, South Korea, Taiwan, and Thailand* (Preliminary). Publication 5510, pp. I-10, II-11 and II-13.

[5] Floor & Decor Holdings, Inc. (2020). Annual Report on Form 10-K for fiscal 2019, filed with the SEC February 20, 2020 (antidumping and countervailing duties on ceramic tile from China).

[6] Prusa, T. J. (2001). On the spread and impact of anti-dumping. *Canadian Journal of Economics*, 34(3), 591-611.

[7] Besedeš, T. and Prusa, T. J. (2017). The Hazardous Effects of Antidumping. *Economic Inquiry*, 55(1), 9-30.

[8] Staiger, R. W. and Wolak, F. A. (1994). Measuring Industry-Specific Protection: Antidumping in the United States. *Brookings Papers on Economic Activity: Microeconomics*, 51-118.

[9] Fajgelbaum, P., Goldberg, P., Kennedy, P. and Khandelwal, A. (2020). The Return to Protectionism. *Quarterly Journal of Economics*, 135(1), 1-55.

[10] Schrammel, M. and Schreiber, S. (2023). How Does Data Aggregation Impact Elasticity of Substitution Estimation? *USITC Economics Working Paper* 2023-10-B.

[11] Imbs, J. and Mejean, I. (2015). Elasticity Optimism. *American Economic Journal: Macroeconomics*, 7(3), 43-83.

[12] Flaaen, A. and Pierce, J. (2019). Disentangling the Effects of the 2018-2019 Tariffs on a Globally Connected U.S. Manufacturing Sector. *Federal Reserve FEDS* 2019-086.

[13] U.S. Census Bureau (2026). International Trade API. https://www.census.gov/data/developers/data-sets/international-trade.html.

[14] Office of the Federal Register (2026). Federal Register API. https://www.federalregister.gov/developers/documentation/api/v1.

[15] Santos Silva, J. M. C. and Tenreyro, S. (2006). The Log of Gravity. *Review of Economics and Statistics*, 88(4), 641-658.

**Other data sources.** ITC Harmonized Tariff Schedule, chapter 99; International Trade Administration antidumping and countervailing duty case index; ITC final determination notices in the Federal Register.

## Appendix A. Data, checks and the January 2025 list

**From notices to cases.** Matching duty notices to import records was the hardest part of the data work. Product codes sit inside the notice text, companion notices about the same case had to be merged, and side notices came out later. Fig. A1 shows each step and what it removed. Of the 935 product codes named in the kept notices, 919 appear in the Census records.

[[FIG:A1|slides/fig/25_matching_funnel.png|From 10,730 Federal Register notices to 502 cases. Most notices were reviews of duties already in place. The 687 that started a new duty formed 502 cases, and 381 had the data for the main comparison. Each bar is one step, with what was dropped and why.|90]]

**Which cases counted.** Of the 502 cases, 381 had trade records before the duty, a rival selling the same product, and 18 months of follow-up. We could classify recovery in 380. Of the 381, the duty stayed in 326 and the ITC found no injury in 45. We couldn't link a final ruling for the other 10. A case and an entry on a monthly list are different things, because one case can put several products on the list.

**Table A1.** Of the declines an analyst checks, the share that hadn't recovered by month 18, by how much of each list is checked. 44 monthly lists, 2020 to 2025.

| Portion of each list checked | Model order | Biggest drop first | Random order |
| --- | ---: | ---: | ---: |
| Top 10% | 85% | 69% | 62% |
| Top 20% | 82% | 70% | 62% |
| Top 30% | 81% | 71% | 62% |

**Which model, and which inputs.** We gave four models the same inputs, training years and lists, and each one ranked its own monthly lists (Table A2). For each alternative model, the 90 percent interval for its difference from boosting included zero. We then refit boosting, adding one group of inputs at a time (Table A3). The jump came when the latest published share joined the case and market inputs. Brackets are 90 percent intervals from resampling whole investigations.

**Table A2.** Four models found lasting declines at about the same rate, and all beat biggest drop first. Share of checked declines that hadn't recovered by month 18, top fifth of each list.

| Model | Hadn't recovered | Difference from boosting, points |
| --- | ---: | ---: |
| Gradient boosting (used) | 82.3% | |
| Random forest | 83.8% | +1.4 [-1.7, 4.9] |
| Logistic regression | 81.6% | -0.7 [-6.5, 3.9] |
| Elastic net | 80.9% | -1.4 [-7.4, 2.9] |
| Biggest drop first (no model) | 70.3% | -12.0 [-15.7, -3.9] |

**Table A3.** Adding the latest share improved precision by 12.3 percentage points. Boosting refit with one group of inputs added at a time.

| Inputs | Hadn't recovered | Change from the step before, points |
| --- | ---: | ---: |
| The case and the market before it | 70.5% | |
| Plus the latest published share | 82.8% | +12.3 [5.1, 15.1] |
| Plus other recent trade measures (used) | 82.3% | -0.5 [-7.1, 3.0] |

**What the analyst gets.** Table A4 shows the top of the January 2025 list, discussed in Section 3.4. Its 36 entries came from ten cases in five investigations, and none were used to train the model. With time for about seven checks, the analyst takes rows 1 to 7. Six of those seven hadn't recovered by month 18. Across all 36 entries, 56 percent hadn't recovered, and biggest drop first did about as well that month. One month is only an example, and Section 3.3 compares all 44 lists.

**Table A4.** The January 2025 list in the model's order, top 9 of 36 entries. The analyst sees the first five columns on the decision date. The last column was known only at month 18.

| Rank | Product | Product code | Country | Latest share, % of pre-duty level | Hadn't recovered by month 18 |
| ---: | --- | --- | --- | ---: | --- |
| 1 | Ferrosilicon | 7202.21.10 | Brazil | 0% | yes |
| 2 | Epoxy resins | 3907.30.00 | Taiwan | 42% | yes |
| 3 | Ferrosilicon | 7202.21.50 | Kazakhstan | 43% | yes |
| 4 | Epoxy resins | 2910.90.91 | India | 58% | yes |
| 5 | 2,4-D acid | 3808.93.15 | India | 59% | no |
| 6 | Ferrosilicon | 7202.21.50 | Brazil | 48% | yes |
| 7 | Ceramic tile | 6914.10.80 | India | 3% | yes |
| 8 | Ceramic tile | 6907.40.90 | India | 17% | no |
| 9 | Ceramic tile | 6907.30.40 | India | 0% | yes |

**The 23 inputs.** Table A5 lists every input to the month-4 model. All of them are public on the decision date. At month 4 the decision indicators always have the same values (0 for confirmed, 0 for lifted and 1 for unknown) and the month is always 4, which is why 19 of the 23 carry information then.

**Table A5.** The model's 23 inputs. Shares are three-month averages measured against the pre-duty level unless stated.

| Group | Input |
| --- | --- |
| Market (months 18 to 7 before the duty) | 1. Import share, 2. share trend, 3. log import value, 4. concentration of supplier shares (Herfindahl index), 5. log number of other suppliers |
| Case information available by the review date | 6. Log of one plus the combined preliminary rates, 7. missing rate indicator, 8. retroactive duties, 9. both types of duty, 10. China indicator |
| Recent trade | 11. Month of decline, 12. months since decline, 13. lowest share, 14. latest share, 15. three-month change in share, 16. fraction of months with no imports, 17. average share in the six months before the duty, 18. change in unit price relative to other suppliers, 19. missing price indicator |
| Timing and decision | 20 to 22. ITC decision indicators (confirmed, lifted, unknown), 23. months since the duty |

**Model settings.** We selected settings (Table A6) by minimizing the mean squared probability error (Brier score) in five-fold cross-validation. Each investigation stayed in one fold. For each test year from 2020 to 2025, training included only cases whose month 18 plus a two-month publication lag fell before January. Within a month, each case had weight one, split across its products.

**Table A6.** Model specifications. Values in braces were tuned, and the others were fixed.

| Model | Implementation (scikit-learn 1.4) | Settings |
| --- | --- | --- |
| Gradient boosting (used) | `HistGradientBoostingClassifier` | depth 2; learning rate 0.05; L2 penalty 1.0; at least 40 rows per leaf; trees {50, 100, 200, 400} |
| Logistic regression | `LogisticRegression`, L2 penalty, standardized inputs | inverse penalty C {0.03, 0.1, 0.3, 1.0} |
| Elastic net | `LogisticRegression`, elastic-net penalty, standardized inputs | C as above; L1 share {0.25, 0.5, 0.75} |
| Random forest | `RandomForestClassifier`, 300 trees | (maximum depth, minimum rows per leaf) {(6, 40), (10, 40), (none, 40), (none, 80)} |
| Biggest drop first | no fitting | latest published share against the pre-duty level, lowest first |

**Code.** The [repository](https://github.com/rahul-mandadi/tariff-rush) includes instructions for reproducing the results. See `results/review_queue_eval.csv`, the saved rankings in `frozen_forecast.csv`, and the interim results in `frozen_forecast_result.csv`.
