# Prediction accuracy

[Benchmark home](../../README.md) · [Computational performance](../computational_performance/README.md) · [Methods and data](methods.md)

**SJARACNe2 recovered a more precise set of DREAM edges, but missed more reference positives.** The Perturb-seq results depended on the type of regulator. Transcription factor (TF) networks generally became smaller and lost recall. Signaling (SIG) networks recovered more responses, with a drop in ranking quality on the follow-up screens.

We compare **SJARACNe v0.3.0 + PR69** with **SJARACNe2 v0.5.0** using explicit settings. The bulk runs used MI p = 0.001, minimum support K = 15 and dynamic DPI offset 0.05. The metacell comparison used p = 0.005, K = 10 and offset 0.05 for both panels. These are the settings evaluated here. The [methods](methods.md) distinguish them from the release defaults and earlier metacell profiles.

## Primary results

![F1 and conditional AUROC for both methods on DREAM, the four THP-1 screens and the six donor screens](figures/accuracy.png)

**F1** measures how well the final edge set balances precision and recall. **Conditional AUROC** measures how well mutual information (MI) ranks positives above negatives among the eligible edges each method retained. A method can rank its retained edges well while missing many positives. The dashed line marks chance ranking at 0.5. [Numerical results](data/summary.tsv)

| Comparison | What changed from PR69 to SJARACNe2 |
| --- | --- |
| [DREAM](dream.md) · 18 networks | F1 rose from **9.54% to 13.23%**. Precision roughly doubled, but recall fell from 22.79% to 15.76%. Conditional AUROC improved on the three classic networks and fell on all 15 Systems Genetics networks. |
| [THP-1](thp1.md) · four tuning screens | Conditional AUROC rose on both conventional screens and fell on both pooled screens for TF and SIG. TF F1 fell on average. SIG F1 rose on average. |
| [Follow-up Perturb-seq](perturbseq_validation.md) · three donors, two screens each | TF ranking improved on average, but both means remained below 0.5. SIG F1 rose from **2.80% to 3.52%** as recall more than doubled. SIG conditional AUROC fell from **0.737 to 0.698**. |

DREAM uses reference network edges. Perturb-seq uses expression changes after perturbation, which can include indirect effects. Compare methods **within a row**. The six follow-up screens were already reviewed when we reconsidered the metacell parameters, so they provide exploratory evidence.

The [THP-1 parameter review](selection.md) ranked 171 settings across the two panels. The setting shown here placed third in each panel when we prioritized F1 within 0.010 of the best qualifying conditional AUROC. Tightening the tolerance changed the TF winner. The newly ranked settings have no independent validation yet.

## How large are the regulons?

![Median outgoing targets per requested hub and adjusted scale-free R² for three bulk cohorts and the two sets of Perturb-seq screens](figures/structure.png)

A regulon here is the set of targets predicted for one hub gene. Medians include hubs with zero targets. The [bulk cohorts](bulk.md) lack reference edges. BRCA100 is especially sparse with SJARACNe2, at 18 targets per TF versus 283 with PR69. In LUAD517 and BLCA406 the TF medians are closer, while SIG medians more than triple.

The size change matters for interpretation. On the donor screens, the mean SIG median rose from about 208 to 449 targets. When we compared the same number of top targets per eligible hub, SIG precision still rose slightly, from 3.60% to 3.94%. TF precision fell from 1.86% to 1.79%.

Adjusted scale-free R² describes how closely the degree distribution follows a fitted line on log scales. It cannot establish edge accuracy or downstream usefulness. The [bulk checks](bulk.md) also show that the larger networks were less stable across resampling runs than the original v0.5.0 defaults.
