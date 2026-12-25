# Prediction accuracy

[Benchmark home](../../README.md) · [Computational performance](../computational_performance/README.md) · [Methods and data](methods.md)

SJARACNe2 improves edge prediction precision and F1 on DREAM benchmarks, enhances TF edge ranking in metacell networks, and substantially increases SIG reference-edge recovery while maintaining broadly comparable ranking performance. These improvements are accompanied by reduced TF coverage and increased SIG regulon sizes.

> In both figures, **SJARACNe** refers to v0.3.0 + PR69 and **SJARACNe2** refers to v0.5.0 with the settings below. The [methods](methods.md) explain how these settings differ from the release defaults.

| SJARACNe2 analysis | MI p-value | Minimum support K | Dynamic DPI offset |
| --- | ---: | ---: | ---: |
| DREAM and bulk | 0.001 | 15 | 0.05 |
| Metacell TF | 0.005 | 10 | 0.05 |
| Metacell SIG | 0.01 | 10 | 0.075 |

## Primary results

![F1 and conditional AUROC for both methods on DREAM, the four THP-1 screens and the six donor screens](figures/accuracy.png)

**F1** measures how well the final edge set balances precision and recall. **Conditional AUROC** measures how well mutual information (MI) ranks positives above negatives among the eligible edges each method retained. A method can rank its retained edges well while missing many positives. The dashed line marks chance ranking at 0.5. [Numerical results](data/summary.tsv)

| Comparison | What changed from SJARACNe to SJARACNe2 |
| --- | --- |
| [DREAM](dream.md) · 18 networks | F1 rose from **9.54% to 13.23%**. Precision roughly doubled, but recall fell from 22.79% to 15.76%. Conditional AUROC improved on the three classic networks and fell on all 15 Systems Genetics networks. |
| [THP-1](thp1.md) · four tuning screens | Conditional AUROC rose on both conventional screens and fell on both pooled screens for TF and SIG. Mean TF F1 fell from 4.70% to 3.29%. Mean SIG F1 rose from **2.75% to 4.12%**. |
| [Follow-up Perturb-seq](perturbseq_validation.md) · three donors, two screens each | TF ranking improved on average, but both means remained below 0.5. Mean SIG F1 rose from **2.80% to 3.51%** and recall from 2.60% to 6.84%. Mean SIG conditional AUROC fell slightly from **0.7366 to 0.7318**. |

DREAM uses reference network edges. Perturb-seq uses expression changes after perturbation, which can include indirect effects. Compare methods **within a row**. The six follow-up screens were already reviewed when we reconsidered the metacell parameters, so they provide exploratory evidence.

The [THP-1 parameter review](selection.md) covers 171 settings. We retained the original SIG profile despite its larger regulons. Compared with [using the TF settings for SIG](data/sig_alternative.tsv), it raised mean THP-1 F1 from 3.43% to 4.12% and donor conditional AUROC from 0.6980 to 0.7318. Donor F1 was nearly unchanged.

## How large are the regulons?

![Median outgoing targets per requested hub and adjusted scale-free R² for LUAD517, BLCA406, THP-1 and the donor screens](figures/structure.png)

A regulon here is the set of targets predicted for one hub gene. Medians include hubs with zero targets. In LUAD517 and BLCA406, TF medians were similar between methods, while SIG medians more than tripled with SJARACNe2. The [bulk cohort tables](bulk.md) also include BRCA100. These cohorts lack reference edges.

On the donor screens, the average of the SIG medians rose from 208 targets with SJARACNe to 611 with SJARACNe2. On average, 13.2% of SJARACNe2 SIG hubs had more than 1,000 targets. SIG precision fell from 3.53% to 2.65% across all eligible predictions. When we compared the same number of top targets per eligible hub, SIG precision rose from 3.54% to 3.79%.

Adjusted scale-free R² describes how closely the degree distribution follows a fitted line on log scales. It cannot establish edge accuracy or downstream usefulness. The [bulk checks](bulk.md) also show that the larger networks were less stable across resampling runs than the original v0.5.0 defaults.
