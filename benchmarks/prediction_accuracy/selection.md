# THP-1 metacell parameter review

[Prediction accuracy](README.md) · [All 171 settings](selection/settings.tsv) · [Four-screen measurements](selection/screens.tsv)

**The main report uses different settings for TF and SIG.** The previous comparison used MI p = 0.005, minimum support K = 10 and dynamic DPI offset 0.05 for both panels. We kept those TF settings and returned to the original December 19 SIG settings of 0.01 / 10 / 0.075.

On THP-1, the original SIG profile raised mean F1 from 3.43% to 4.12%, conditional AUROC from 0.6623 to 0.6642 and recall from 4.07% to 5.64% relative to the previous comparison. It also produced larger regulons. Its mean size ratio of 2.935 exceeded the sweep's 2.5 ceiling. We made an exception for SIG because we prioritized recovery and ranking over a size limit that has no established link to downstream utility. The historical ranks below retain that limit.

This exploratory review reuses the [THP-1 v0.5.0 CUDA sweep](../thp1_perturbseq/metacell_2026-12-19/README.md) with 100 resamples and dynamic DPI. We replaced precision at 100 with F1 **after seeing the six external datasets**. Only THP-1 measurements enter the ranking. The new first-place settings still need independent evaluation.

## Where F1 and ranking trade off

Parameters are MI p-value / minimum support K / dynamic DPI offset. **Report** marks the settings shown in the current figures. **Dec 19** identifies the original profiles. **Previous SIG** uses the same settings as the report's TF panel. Both Dec 19 profiles passed the coverage check but fell outside the size limits. The remaining rows form the Pareto frontier among settings that passed both checks.

| Network | p / K / offset | Mean F1 | Conditional AUROC | Recall | Size ratio | Rank 0.010 | Rank 0.005 |
|---|---|---:|---:|---:|---:|---:|---:|
| TF · Dec 19 | 0.002 / 10 / 0.05 | 0.027183 | 0.641826 | 3.46% | 0.461 | Size | Size |
| TF | 0.002 / 5 / 0.025 | 0.031474 | 0.638092 | 3.75% | 0.573 | 4 | **1** |
| TF · **Report** | 0.005 / 10 / 0.05 | 0.032915 | 0.636453 | 4.07% | 0.523 | 3 | — |
| TF | 0.005 / 5 / 0.025 | 0.036102 | 0.634464 | 4.33% | 0.721 | 2 | — |
| TF | 0.005 / 5 / 0.05 | 0.038889 | 0.634308 | 5.26% | 0.908 | **1** | — |
| TF | 0.005 / 5 / 0.10 | 0.043739 | 0.630609 | 7.29% | 1.392 | — | — |
| SIG · **Report** (Dec 19) | 0.01 / 10 / 0.075 | 0.041210 | 0.664193 | 5.64% | 2.935 | Size | Size |
| SIG | 0.005 / 10 / 0.0375 | 0.033328 | 0.663610 | 3.77% | 1.880 | 4 | 3 |
| Previous SIG | 0.005 / 10 / 0.05 | 0.034321 | 0.662322 | 4.07% | 2.095 | 3 | 2 |
| SIG | 0.0075 / 10 / 0.05 | 0.036707 | 0.660542 | 4.45% | 2.265 | **1** | **1** |

“Size” means the size check excluded the setting. A dash means the AUROC loss exceeds the tolerance. Ranks include all settings that meet the limits, even those outside the frontier. Tightening the AUROC tolerance from 0.010 to 0.005 changes the first-place TF setting. The same SIG setting ranks first at both tolerances.

## Median targets per requested hub

Medians include hubs with zero targets. PR69 is SJARACNe v0.3.0 + PR69. The largest SIG size difference occurs on conventionalKD. Its median rises from 131 targets with PR69 to 528 with the previous SIG setting and 621 with the report's SIG setting.

| Network | Setting | cellpooledKD | cellpooledKO | conventionalKD | conventionalKO |
|---|---|---:|---:|---:|---:|
| TF | PR69 | 567 | 355 | 414 | 523 |
| TF | Dec 19 | 45 | 47 | 424 | 318 |
| TF | **Report** | 128 | 125.5 | 392 | 295 |
| TF | First at 0.010 | 361 | 332.5 | 544 | 390 |
| TF | First at 0.005 | 155 | 147 | 421 | 307 |
| SIG | PR69 | 182 | 189 | 131 | 156 |
| SIG | **Report** (Dec 19) | 438 | 422 | 621 | 368 |
| SIG | Previous SIG | 205 | 214 | 528 | 326 |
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
