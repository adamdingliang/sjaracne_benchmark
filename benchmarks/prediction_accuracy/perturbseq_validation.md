# Follow-up Perturb-seq screens

[Prediction accuracy](README.md) · [THP-1](thp1.md) · [Methods](methods.md) · [Measurements](data/metacell.tsv)

Each of three donors contributed an activation screen and an inhibition screen. These are **three paired donors**. The original THP-1 profiles had already been tested on these data before we reconsidered regulon sizes and changed the selection criteria. The comparison below is exploratory. The [new parameter ranking](selection.md) uses THP-1 only.

## Results by screen

Each pair reads **SJARACNe v0.3.0 + PR69 → SJARACNe2 v0.5.0** with p = 0.005, K = 10 and dynamic DPI offset 0.05. Each screen has equal weight within its panel. F1, conditional AUROC and recall use eligible perturbed sources. The median and adjusted scale-free R² describe the full network.

| Screen | Panel | Eligible hubs | F1 | Conditional AUROC | Recall | Median targets | Adj. R² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D1 activation | TF | 5 | 1.12% → 0.83% | 0.3852 → 0.4708 | 1.18% → 0.70% | 426 → 170 | 0.559 → 0.811 |
| D1 inhibition | TF | 9 | 1.32% → 1.40% | 0.2977 → 0.2795 | 3.79% → 3.35% | 462 → 399 | 0.620 → 0.671 |
| D2 activation | TF | 5 | 1.81% → 1.65% | 0.5962 → 0.5257 | 2.83% → 1.91% | 459 → 335 | 0.557 → 0.739 |
| D2 inhibition | TF | 7 | 2.21% → 1.73% | 0.5037 → 0.5391 | 7.47% → 4.42% | 477 → 328 | 0.544 → 0.707 |
| D3 activation | TF | 6 | 4.25% → 3.95% | 0.4708 → 0.5170 | 4.67% → 3.57% | 449 → 315 | 0.596 → 0.726 |
| D3 inhibition | TF | 9 | 3.19% → 2.52% | 0.3644 → 0.4627 | 6.84% → 4.73% | 521.5 → 449.5 | 0.570 → 0.640 |
| D1 activation | SIG | 6 | 3.17% → 4.65% | 0.5081 → 0.5153 | 2.13% → 3.77% | 195 → 294 | 0.524 → 0.841 |
| D1 inhibition | SIG | 5 | 1.80% → 2.29% | 0.6468 → 0.7765 | 1.84% → 3.96% | 193 → 455 | 0.677 → 0.719 |
| D2 activation | SIG | 7 | 3.77% → 3.76% | 0.7488 → 0.6014 | 4.10% → 7.23% | 213 → 485 | 0.559 → 0.746 |
| D2 inhibition | SIG | 4 | 0.99% → 3.12% | 0.7719 → 0.7715 | 0.84% → 4.35% | 211 → 415 | 0.686 → 0.741 |
| D3 activation | SIG | 6 | 4.06% → 4.71% | 0.8169 → 0.6352 | 4.46% → 12.89% | 206 → 520 | 0.608 → 0.724 |
| D3 inhibition | SIG | 3 | 3.04% → 2.62% | 0.9268 → 0.8881 | 2.21% → 2.89% | 227 → 524 | 0.664 → 0.719 |

- **TF.** Recall fell on all six screens. Mean F1 dropped from 2.31% to 2.01%. Conditional AUROC rose from 0.4364 to 0.4658. The low values and small number of eligible hubs limit claims about TF ranking.
- **SIG.** Recall rose on all six screens. Mean F1 rose from 2.80% to 3.52%, while conditional AUROC fell from 0.7366 to 0.6980. The largest ranking losses occurred on D2 and D3 activation.

## Why the set of predicted edges matters

When we score only the eligible edges both methods kept, mean SIG AUROC changes little. This suggests the broader set of retained predictions matters for the decline above. It cannot identify the effect of any single parameter.

| Panel | Shared-edge AUROC | Precision at matched target counts | Hubs with 20–1,000 targets |
| --- | ---: | ---: | ---: |
| TF | 0.4616 → 0.5301 | 1.86% → 1.79% | 98.05% → 90.97% |
| SIG | 0.7402 → 0.7433 | 3.60% → 3.94% | 95.74% → 86.76% |

Each cell averages six screen summaries. Matching gives each eligible hub its smaller predicted target count across methods. The size interval is illustrative. Neither that interval nor the degree fit demonstrates downstream activity accuracy.

## Reference and scope

The workflows shared the same control metacells (SuperCell γ = 10), input hub lists and response labels within each screen. We used the supplied log fold changes. Eligible perturbations had at least 20 retained cells, with self log fold change above 0.1 for activation or below −0.1 for inhibition. A positive response required absolute log fold change above 0.25 in a nonself target present in the expression matrix.

**TF scoring used TF-only regulators. SIG scoring used regulators annotated as both TF and SIG.** These screens leave performance on SIG-only regulators unresolved. This differs from the [THP-1 reference](thp1.md). The repository provides screen summaries and omits individual cell records and gene-level responses.

The [December 19 settings](data/dec19.tsv) yielded mean conditional AUROC of 0.4897 for TF and 0.7318 for SIG on these same screens. Mean F1 was 1.66% and 3.51%, respectively. The evaluated settings also changed the mean of the screen medians from 212 to 333 targets for TF and from 611 to 449 for SIG.
