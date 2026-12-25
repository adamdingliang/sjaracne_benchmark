# DREAM reference networks

[Prediction accuracy](README.md) · [Methods](methods.md) · [All 18 networks](data/dream.tsv)

**SJARACNe2 improved F1 on 17 of 18 networks and recovered fewer positives on all 18.** The conditional AUROC result depends on the network family. It increased on each classic DREAM5 network and decreased on each Systems Genetics A network.

## Results by group

Each pair reads **SJARACNe v0.3.0 + PR69 → SJARACNe2 v0.5.0** with p = 0.001, K = 15 and dynamic DPI offset 0.05. Each of the six groups has equal weight. Each Systems Genetics group averages five networks.

| Group | F1 | Conditional AUROC | Precision | Recall | Median targets |
| --- | ---: | ---: | ---: | ---: | ---: |
| N1 | 18.36% → 23.54% | 0.7518 → 0.8559 | 11.86% → 17.58% | 40.55% → 35.59% | 63.0 → 39.0 |
| N3 | 9.13% → 9.85% | 0.6436 → 0.6934 | 6.32% → 8.49% | 16.41% → 11.71% | 113.5 → 57.0 |
| N4 | 4.51% → 3.52% | 0.4929 → 0.5344 | 3.65% → 3.64% | 5.89% → 3.40% | 126.0 → 78.0 |
| A100 | 5.55% → 8.44% | 0.7035 → 0.5922 | 3.45% → 13.96% | 15.56% → 6.06% | 17.0 → 0.8 |
| A300 | 8.13% → 15.18% | 0.7669 → 0.6027 | 4.92% → 15.92% | 26.07% → 14.78% | 19.0 → 2.6 |
| A999 | 11.58% → 18.85% | 0.7701 → 0.6294 | 7.26% → 16.40% | 32.24% → 22.98% | 15.4 → 4.2 |
| **Mean** | **9.54% → 13.23%** | **0.6881 → 0.6513** | **6.25% → 12.66%** | **22.79% → 15.76%** | **59.0 → 30.3** |

N1, N3 and N4 score only explicitly labeled directed pairs. Their edge counts and target medians also include predictions outside the labels. A100, A300 and A999 use all 1,000 genes as potential sources, with 999,000 directed nonself pairs per network. The group labels specify the number of observations. The 0.8 in A100 is a mean of five medians. It reflects many sources with no targets.

## What tuning changed

The parameter search used all six groups. Relative to the v0.5.0 release settings, the chosen setting increased mean conditional AUROC and recall while giving up 0.14 percentage points of F1. The second seed block checked resampling variability on the same data.

| SJARACNe2 setting | Seeds | F1 | Conditional AUROC | Recall | Active hubs |
| --- | --- | ---: | ---: | ---: | ---: |
| Release · K = 20, offset 0.025 | 1–100 | 13.37% | 0.6371 | 14.68% | 86.34% |
| Evaluated · K = 15, offset 0.05 | 1–100 | 13.23% | 0.6513 | 15.76% | 89.62% |
| Release | 101–200 | 13.29% | 0.6371 | 14.58% | 86.26% |
| Evaluated | 101–200 | 13.22% | 0.6509 | 15.72% | 89.70% |

Six of [80 settings](data/dream_rankings.tsv) passed all safeguards. Relative to the release, the search required at least 95% of mean F1 and 90% of each group's F1. It also protected recall and median targets in every group, A100 active-hub fraction and mean conditional AUROC. Two settings fell within 0.005 of the best qualifying mean AUROC. Higher mean F1 decided between them.

**The exact choice is sensitive to dataset composition.** With one group omitted at a time, only the A300 omission selected the same setting. The other five fits chose p = 0.002. The [six omission checks](data/dream_held_out.tsv) compare each refit against the release on its omitted group. The main table describes tuning performance.

## Relation to the original figures

The [November comparison](../legacy_vs_sjaracne2_2026-11-09/README.md) and its [bar plots](../legacy_vs_sjaracne2_2026-11-09/bars/README.md) use older SJARACNe2 settings. The [ROC curves](../legacy_vs_sjaracne2_2026-11-09/roc/README.md) also include missing predictions in one bottom tie. On that fixed universe, mean AUROC is 0.6025 for PR69 and 0.5739 for the evaluated setting. Mean average precision is 0.0592 and 0.0667, respectively.
