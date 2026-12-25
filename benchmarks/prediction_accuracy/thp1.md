# THP-1 metacell results

[Prediction accuracy](README.md) · [Parameter review](selection.md) · [Follow-up screens](perturbseq_validation.md) · [Measurements](data/metacell.tsv)

**The pooled and conventional screens give opposite answers about ranking.** Conditional AUROC fell on the two pooled screens and rose on both conventional screens in each panel. The TF networks recovered fewer positives on every screen and the SIG networks recovered more. The SIG gain came with lower F1 on both conventional screens.

## Results by screen

Each pair reads **SJARACNe v0.3.0 + PR69 → SJARACNe2 v0.5.0** with p = 0.005, K = 10 and dynamic DPI offset 0.05. Each screen has equal weight within its panel. F1, conditional AUROC and recall use eligible perturbed sources. The median and adjusted scale-free R² describe the full network.

| Screen | Panel | Eligible hubs | F1 | Conditional AUROC | Recall | Median targets | Adj. R² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| cellpooledKD | TF | 5 | 9.69% → 4.84% | 0.5711 → 0.5342 | 7.50% → 2.90% | 567 → 128 | 0.574 → 0.781 |
| cellpooledKO | TF | 16 | 4.69% → 4.95% | 0.5308 → 0.5147 | 7.34% → 5.56% | 355 → 125.5 | 0.659 → 0.749 |
| conventionalKD | TF | 37 | 2.74% → 1.89% | 0.5866 → 0.7056 | 7.17% → 3.83% | 414 → 392 | 0.726 → 0.683 |
| conventionalKO | TF | 22 | 1.68% → 1.49% | 0.6141 → 0.7914 | 9.60% → 3.99% | 523 → 295 | 0.647 → 0.749 |
| cellpooledKD | SIG | 41 | 3.87% → 5.88% | 0.6071 → 0.5395 | 2.26% → 3.66% | 182 → 205 | 0.681 → 0.841 |
| cellpooledKO | SIG | 104 | 3.45% → 5.27% | 0.5689 → 0.5291 | 3.13% → 5.78% | 189 → 214 | 0.646 → 0.837 |
| conventionalKD | SIG | 273 | 2.09% → 1.58% | 0.6622 → 0.7104 | 2.07% → 3.73% | 131 → 528 | 0.803 → 0.705 |
| conventionalKO | SIG | 184 | 1.59% → 0.99% | 0.7576 → 0.8703 | 2.73% → 3.10% | 156 → 326 | 0.797 → 0.751 |

The mean TF F1 dropped from 4.70% to 3.29%. For SIG it rose from 2.75% to 3.43%. At [equal target counts per eligible hub](methods.md), mean precision fell from 5.71% to 5.31% for TFs and rose from 5.30% to 5.94% for SIGs.

## What the screens measure

Networks used non-targeting control cells grouped into metacells. The perturbation responses came from separate single cells. KD denotes knockdown and KO denotes knockout.

| Screen | Control cells | SuperCell γ | Metacells | Per resample |
| --- | ---: | ---: | ---: | ---: |
| cellpooledKD | 424 | 4 | 106 | 85 |
| cellpooledKO | 959 | 8 | 120 | 96 |
| conventionalKD | 2,467 | 20 | 123 | 99 |
| conventionalKO | 4,710 | 20 | 236 | 189 |

**cellpooledKD is the low-cell-count check.** It contributed only five eligible TFs. The table and means retain this screen, but its large TF F1 drop alone cannot establish how the methods compare elsewhere. The available data do not isolate cell count as the cause.

A perturbation needed at least 20 single-guide cells before expression QC, self log fold change below −0.1 and a TF-only or SIG-only annotation. The inference panels also included dual-annotated hubs. We used stored normalized expression and scran `findMarkers` to compare each perturbation with controls. Eligible nonself targets with absolute log fold change above 0.25 counted as positives.

## Why these numbers differ from scMINER

For conventionalKD SIG, the published Figure 6a reports 0.75. On our reconstructed PR69 graph, applying the authors' scoring procedure gave 0.6441. Restricting the same graph to eligible perturbed sources and giving tied scores half credit yielded 0.6622. Both calculations contained the same 913 positives. Scoring explains only part of the difference. The original preselected regulator list was unavailable, and we recovered 273 eligible SIGs versus 294 reported.

The [December 19 study](../thp1_perturbseq/metacell_2026-12-19/README.md#reproducing-scminer-figure-6) documents the reconstruction, including a successful check of the published IFNGR2 example. Its main figure used **different metacell settings**. The [earlier profile measurements](data/dec19.tsv) and [review of 171 settings](selection.md) show the sensitivity of these conclusions to the parameter choice.
