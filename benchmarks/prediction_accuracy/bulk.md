# Bulk tumor networks

[Prediction accuracy](README.md) · [Cohort definitions](../../docs/BULK_DATASETS.md) · [Measurements for both seed blocks](data/bulk.tsv)

The tumor cohorts have no directed reference network for this comparison. We can measure how many targets each hub receives, how the degree distribution changes and whether a different set of resamples recovers similar edges. F1 and AUROC would require reference labels.

## Final network size and topology

Each pair reads **SJARACNe v0.3.0 + PR69 → SJARACNe2 v0.5.0** with p = 0.001, K = 15 and dynamic DPI offset 0.05. The SJARACNe2 columns use seeds 1–100.

| Cohort | Panel | Directed edges | Median targets | Adjusted scale-free R² |
| --- | --- | ---: | ---: | ---: |
| BRCA100 | TF | 800,099 → 137,989 | 283 → 18 | 0.262 → 0.800 |
| BRCA100 | SIG | 851,887 → 625,656 | 71 → 20 | 0.455 → 0.919 |
| LUAD517 | TF | 442,965 → 361,275 | 182 → 151 | 0.794 → 0.764 |
| LUAD517 | SIG | 633,732 → 1,846,609 | 53 → 165 | 0.828 → 0.800 |
| BLCA406 | TF | 382,365 → 366,967 | 162 → 159 | 0.833 → 0.845 |
| BLCA406 | SIG | 595,101 → 2,250,748 | 49 → 199 | 0.897 → 0.866 |

The two workflows used the same requested hubs in each comparison. BRCA100 has 2,608 TFs and 10,680 SIGs. LUAD517 has 1,929 and 9,464. BLCA406 has 1,920 and 9,428. The [median and R² definitions](methods.md) treat isolated hubs differently.

**BRCA100 remains a sparse case.** Nearly all requested TFs and SIGs have targets under the evaluated settings, yet the median sizes fall sharply relative to PR69. Cohorts differ in sample count, expression and hub lists. These comparisons cannot isolate the effect of sample size.

## Tradeoff against SJARACNe2 release settings

Here both columns compare **original v0.5.0 defaults → evaluated settings**. Each setting used two blocks of 100 resamples, seeds 1–100 and 101–200. Jaccard overlap divides the number of shared directed edges by the number present in either block. The median uses the first block.

| Cohort | Panel | Median targets | Jaccard overlap |
| --- | --- | ---: | ---: |
| BRCA100 | TF | 9 → 18 | 0.686 → 0.667 |
| BRCA100 | SIG | 4 → 20 | 0.724 → 0.683 |
| LUAD517 | TF | 110 → 151 | 0.772 → 0.745 |
| LUAD517 | SIG | 117 → 165 | 0.791 → 0.763 |
| BLCA406 | TF | 112 → 159 | 0.742 → 0.716 |
| BLCA406 | SIG | 133 → 199 | 0.771 → 0.741 |

The evaluated settings increased median size and **reduced repeat overlap in all six comparisons**. Larger networks with strong degree fits can still be less reproducible. The [DREAM study](dream.md) informed the TF setting. The SIG comparison tested whether the same parameters transferred to bulk SIG networks. These cohorts provide no direct evidence of a gain in SIG prediction accuracy.

See the [original bulk comparison](../legacy_vs_sjaracne2_2026-11-09/README.md) for PR69 provenance and the [algorithm studies](../../docs/algorithm_development.md) for the sampling and pruning choices.
