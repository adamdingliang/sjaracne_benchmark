# Follow-up Perturb-seq screens

[Prediction accuracy](README.md) · [THP-1](thp1.md) · [Methods](methods.md) · [Measurements](data/metacell.tsv)

Each of three donors contributed an activation screen and an inhibition screen. These are **three paired donors**. We tested the original THP-1 profiles on these screens before reconsidering regulon size and the selection criteria. The [parameter ranking](selection.md) uses THP-1 alone. We reviewed these follow-up results before deciding to retain the original SIG settings, so they provide exploratory evidence.

## Results by screen

Each pair reads **SJARACNe v0.3.0 + PR69 → SJARACNe2 v0.5.0**. Both metacell panels use K = 10. TF uses MI p = 0.005 and dynamic DPI offset 0.05. SIG uses p = 0.01 and offset 0.075. Each screen has equal weight within its panel. F1, conditional AUROC and recall use eligible perturbed sources. The median and adjusted scale-free R² describe the full network.

| Screen | Panel | Eligible hubs | F1 | Conditional AUROC | Recall | Median targets | Adj. R² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| D1 activation | TF | 5 | 1.12% → 0.83% | 0.3852 → 0.4708 | 1.18% → 0.70% | 426 → 170 | 0.559 → 0.811 |
| D1 inhibition | TF | 9 | 1.32% → 1.40% | 0.2977 → 0.2795 | 3.79% → 3.35% | 462 → 399 | 0.620 → 0.671 |
| D2 activation | TF | 5 | 1.81% → 1.65% | 0.5962 → 0.5257 | 2.83% → 1.91% | 459 → 335 | 0.557 → 0.739 |
| D2 inhibition | TF | 7 | 2.21% → 1.73% | 0.5037 → 0.5391 | 7.47% → 4.42% | 477 → 328 | 0.544 → 0.707 |
| D3 activation | TF | 6 | 4.25% → 3.95% | 0.4708 → 0.5170 | 4.67% → 3.57% | 449 → 315 | 0.596 → 0.726 |
| D3 inhibition | TF | 9 | 3.19% → 2.52% | 0.3644 → 0.4627 | 6.84% → 4.73% | 521.5 → 449.5 | 0.570 → 0.640 |
| D1 activation | SIG | 6 | 3.17% → 6.19% | 0.5081 → 0.5138 | 2.13% → 6.55% | 195 → 594 | 0.524 → 0.764 |
| D1 inhibition | SIG | 5 | 1.80% → 2.06% | 0.6468 → 0.8387 | 1.84% → 3.96% | 193 → 516 | 0.677 → 0.686 |
| D2 activation | SIG | 7 | 3.77% → 3.19% | 0.7488 → 0.6544 | 4.10% → 7.95% | 213 → 674 | 0.559 → 0.656 |
| D2 inhibition | SIG | 4 | 0.99% → 2.84% | 0.7719 → 0.8023 | 0.84% → 5.02% | 211 → 563 | 0.686 → 0.694 |
| D3 activation | SIG | 6 | 4.06% → 4.17% | 0.8169 → 0.6931 | 4.46% → 14.38% | 206 → 744 | 0.608 → 0.619 |
| D3 inhibition | SIG | 3 | 3.04% → 2.62% | 0.9268 → 0.8883 | 2.21% → 3.15% | 227 → 573 | 0.664 → 0.672 |

- **TF.** Recall fell on all six screens. Mean F1 dropped from 2.31% to 2.01%. Conditional AUROC rose from 0.4364 to 0.4658. The low values and small number of eligible hubs limit claims about TF ranking.
- **SIG.** Recall rose on all six screens, from 2.60% to 6.84% on average. Mean F1 rose from 2.80% to 3.51%. Mean conditional AUROC changed from 0.7366 to 0.7318. A large improvement on D1 inhibition offset much of the decline on D2 and D3 activation.

## Why the set of predicted edges matters

On the edges both methods kept, SIG AUROC was slightly higher for SJARACNe2. Precision across all eligible SIG predictions declined from 3.53% to 2.65%. When we gave the methods equal numbers of targets per hub, precision rose slightly.

| Panel | Shared-edge AUROC | Precision at matched target counts | Hubs with 20–1,000 targets |
| --- | ---: | ---: | ---: |
| TF | 0.4616 → 0.5301 | 1.86% → 1.79% | 98.05% → 90.97% |
| SIG | 0.7475 → 0.7529 | 3.54% → 3.79% | 95.74% → 80.30% |

Each cell averages six screen summaries. Matching gives each eligible hub its smaller predicted target count across methods. The size interval is illustrative. Neither that interval nor the degree fit demonstrates downstream activity accuracy.

## Reference and scope

The workflows shared the same control metacells (SuperCell γ = 10), input hub lists and response labels within each screen. We used the supplied log fold changes. Eligible perturbations had at least 20 retained cells, with self log fold change above 0.1 for activation or below −0.1 for inhibition. A positive response required absolute log fold change above 0.25 in a nonself target present in the expression matrix.

**TF scoring used TF-only regulators. SIG scoring used regulators annotated as both TF and SIG.** These screens leave performance on SIG-only regulators unresolved. This differs from the [THP-1 reference](thp1.md). The repository provides screen summaries and omits individual cell records and gene-level responses.

## Sensitivity to metacell settings

For SIG, the [alternative settings](data/sig_alternative.tsv) used p = 0.005, K = 10 and offset 0.05. Relative to that alternative, retaining the [December 19 SIG settings](data/dec19.tsv) raised mean conditional AUROC from 0.6980 to 0.7318, with similar F1 (3.52% versus 3.51%). The mean of the screen medians increased from 449 to 611 targets. The mean fraction of SIG hubs with more than 1,000 targets rose from 4.7% to 13.2%.

For TF, the December 19 settings yielded mean conditional AUROC of 0.4897, mean F1 of 1.66% and a mean of 212 targets across the screen medians. The TF settings in this report yielded 0.4658, 2.01% and 333, respectively.
