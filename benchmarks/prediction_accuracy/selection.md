# THP-1 metacell parameter review

[Prediction accuracy](README.md) · [All 171 settings](selection/settings.tsv) · [Four-screen measurements](selection/screens.tsv)

**The previously evaluated setting ranks third for both TF and SIG** when we rank by F1 within 0.010 of the best qualifying conditional AUROC. The first-place TF setting changes when we tighten that tolerance to 0.005. The SIG choice is stable, but it gives up both F1 and AUROC relative to the December 19 profile to keep target counts closer to the historical baseline.

This exploratory review reuses the [THP-1 v0.5.0 CUDA sweep](../thp1_perturbseq/metacell_2026-12-19/README.md) with 100 resamples and dynamic DPI. We replaced precision at 100 with F1 **after seeing the six external datasets**. Only THP-1 measurements enter the ranking. The new first-place settings still need independent evaluation.

## Where F1 and ranking trade off

Parameters are MI p-value / minimum support K / dynamic DPI offset. **Evaluated** denotes the earlier recommendation of 0.005 / 10 / 0.05. **Dec 19** identifies the original metacell profiles. Both pass coverage and fail the mean size limit. All other rows form the Pareto frontier after both safeguards. No other qualifying setting improves one primary metric without reducing the other.

| Network | p / K / offset | Mean F1 | Conditional AUROC | Recall | Size ratio | Rank 0.010 | Rank 0.005 |
|---|---|---:|---:|---:|---:|---:|---:|
| TF · Dec 19 | 0.002 / 10 / 0.05 | 0.027183 | 0.641826 | 3.46% | 0.461 | Size | Size |
| TF | 0.002 / 5 / 0.025 | 0.031474 | 0.638092 | 3.75% | 0.573 | 4 | **1** |
| TF · Evaluated | 0.005 / 10 / 0.05 | 0.032915 | 0.636453 | 4.07% | 0.523 | 3 | — |
| TF | 0.005 / 5 / 0.025 | 0.036102 | 0.634464 | 4.33% | 0.721 | 2 | — |
| TF | 0.005 / 5 / 0.05 | 0.038889 | 0.634308 | 5.26% | 0.908 | **1** | — |
| TF | 0.005 / 5 / 0.10 | 0.043739 | 0.630609 | 7.29% | 1.392 | — | — |
| SIG · Dec 19 | 0.01 / 10 / 0.075 | 0.041210 | 0.664193 | 5.64% | 2.935 | Size | Size |
| SIG | 0.005 / 10 / 0.0375 | 0.033328 | 0.663610 | 3.77% | 1.880 | 4 | 3 |
| SIG · Evaluated | 0.005 / 10 / 0.05 | 0.034321 | 0.662322 | 4.07% | 2.095 | 3 | 2 |
| SIG | 0.0075 / 10 / 0.05 | 0.036707 | 0.660542 | 4.45% | 2.265 | **1** | **1** |

A dash means the AUROC loss exceeds the tolerance. Ranks include all settings that meet the limits, even those outside the frontier.

## Median targets per requested hub

Medians include hubs with zero targets. PR69 is SJARACNe v0.3.0 + PR69. The four-screen mean can hide large discrepancies. For example, the evaluated SIG setting gives 528 targets per hub on conventionalKD, about four times the PR69 median, despite passing the mean size limit.

| Network | Setting | cellpooledKD | cellpooledKO | conventionalKD | conventionalKO |
|---|---|---:|---:|---:|---:|
| TF | PR69 | 567 | 355 | 414 | 523 |
| TF | Dec 19 | 45 | 47 | 424 | 318 |
| TF | Evaluated | 128 | 125.5 | 392 | 295 |
| TF | First at 0.010 | 361 | 332.5 | 544 | 390 |
| TF | First at 0.005 | 155 | 147 | 421 | 307 |
| SIG | PR69 | 182 | 189 | 131 | 156 |
| SIG | Dec 19 | 438 | 422 | 621 | 368 |
| SIG | Evaluated | 205 | 214 | 528 | 326 |
| SIG | First at both | 328 | 317 | 481 | 298 |

Treat **cellpooledKD** as a low-cell-count robustness check. Its 424 non-targeting cells formed 106 metacells and only 5 TFs and 41 SIGs were eligible for scoring. It receives the same weight as each other screen. Perturbation responses can be indirect, and the size limits reflect a preference for regulon sizes near PR69. These results do not establish downstream utility.

## How the ranking works

Each screen contributes one F1 and one conditional AUROC. F1 is twice the number of recovered reference positives divided by the sum of eligible predictions and all reference positives. Recall is the fraction of reference positives recovered. Eligible predictions connect a qualifying perturbed hub to a different expressed gene. Conditional AUROC ranks only those predictions by MI, with half credit for ties. It can rise as positives disappear from the predicted network.

1. Require at least as many recovered positives **on each screen** as the original v0.5.0 CUDA run. In the column order above, the minimum counts are 48, 32, 188 and 59 for TF (0.001 / 20 / 0.025) and 258, 197, 1,417 and 344 for SIG (0.0005 / 20 / 0.025).
2. Find the highest mean conditional AUROC among settings passing coverage, **before** checking size. This fixes the reference at 0.641826 for TF and 0.664193 for SIG.
3. Divide each screen's median by its PR69 median, then average the four ratios. Require 0.5–1.5 for TF or 1.0–2.5 for SIG, inclusive. The narrower preferred ranges of 0.7–1.2 and 1.0–2.0 are descriptive only.
4. Keep settings within 0.010 of the reference AUROC and rank by highest mean F1. Repeat at 0.005. Break ties by higher mean AUROC, then increasing p, K and offset. Use full precision throughout. There is no weighted score.

| Network | Tested | Pass coverage | Also pass size | Within 0.010 | Within 0.005 |
|---|---:|---:|---:|---:|---:|
| TF | 80 | 41 | 19 | 7 | 1 |
| SIG | 91 | 48 | 31 | 7 | 3 |

## Reproduce the review

From the repository root, run `python benchmarks/prediction_accuracy/selection/rerank.py --check` with Python 3.9 or newer. Omit `--check` to rebuild the [settings table](selection/settings.tsv). The [script](selection/rerank.py) uses the standard library and 684 [screen summaries](selection/screens.tsv) from the December 23 review. It recomputes F1, filters and ranks from saved counts and conditional AUROCs. It does not infer networks or recompute individual MI ranks.

In the tables, `pb` is the MI p-value, `emitted_auroc` is conditional AUROC, `baseline_median` is the PR69 median and `min_hits` is the coverage floor. The optional `--source` argument takes the original folder containing `per_screen.tsv` and `rankings.tsv` to check the historical filters and export the screen summaries.
