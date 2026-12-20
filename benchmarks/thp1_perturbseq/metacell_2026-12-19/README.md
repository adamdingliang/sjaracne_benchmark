# THP-1 Perturb-seq benchmark for SJARACNe and SJARACNe2

19 December 2026 · Four screens from one cell line · Parameter selection

## Main findings

**SJARACNe2 had higher conditional AUROC in five of eight comparisons** against SJARACNe v0.3.0 + PR69. It scored higher for both transcription factor (TF) and signaling regulator (SIG) networks on both conventional screens. On the pooled screens, it scored higher only for cellpooledKO TF.

![Conditional AUROC for SJARACNe and SJARACNe2 by screen and network, with median targets per hub gene for SJARACNe2](THP1_conditional_AUROC_by_screen.png)

**Figure 1.** The two scores compare the historical workflow with SJARACNe2 v0.5.0 using the selected metacell settings. Shading marks the higher AUROC in each row. AUROC uses predictions from eligible perturbed hubs. The median counts targets across all requested hub genes in the corresponding SJARACNe2 network, including hubs with zero targets. See the [AUROC values](#conditional-auroc-by-screen) and [network sizes and medians](#network-size-and-structure).

### Effect of changing the v0.5.0 defaults

We also compared two sets of SJARACNe2 parameters on the same metacell inputs. Switching from the bulk defaults to the selected metacell settings raised mean conditional AUROC from **0.6154 to 0.6418** for TF and from **0.6373 to 0.6642** for SIG.

**The tradeoff was larger networks and lower conditional AUPRC.** The new settings recovered more reference positives on all four screens, but mean coverage was still only 3.46% for TF and 5.64% for SIG. Precision among the top 100 predictions rose from 9.5% to 11.0% for TF and fell from 23.0% to 22.5% for SIG.

All four screens informed selection. These results measure performance on the tuning data. Independent validation on six additional Perturb-seq datasets is planned.

## Selected parameters

The bulk settings are the v0.5.0 defaults. The metacell settings were selected on matrices whose columns already represent metacells. Both use 100 resamples and one final pruning step based on the data processing inequality (DPI).

| Profile | Network | MI p-value | Minimum support K | Dynamic DPI offset |
|---|---|---:|---:|---:|
| Bulk | TF | 0.001 | 20 | 0.025 |
| Bulk | SIG | 0.0005 | 20 | 0.025 |
| Metacell | TF | 0.002 | 10 | 0.05 |
| Metacell | SIG | 0.01 | 10 | 0.075 |

K counts distinct resamples supporting an edge. The MI p-value determines the per-resample cutoff. It does not estimate the biological false discovery rate. The offset changes the tolerance for pruning indirect interactions.

To reproduce the selected settings with the released v0.5.0 CLI, use `--network-type TF -pb 0.002 -k 10 --dpi-offset 0.05` or `--network-type SIG -pb 0.01 -k 10 --dpi-offset 0.075` with the matching hub list and `--mi-backend cuda`.

## Performance on the four screens

Each screen has equal weight in these means. The historical CPU baseline uses v0.3.0 + PR69. The bulk and metacell comparisons use the same v0.5.0 CUDA scorer, metacell matrices, regulator lists, perturbation labels and seeds. The metacell row uses the newly selected parameter values, which were supplied explicitly during benchmarking.

| Network | Method | Conditional AUROC | Precision@100 | Positive coverage | Conditional AUPRC | Fixed-universe AUPRC |
|---|---|---:|---:|---:|---:|---:|
| TF | v0.3.0 + PR69 | 0.5757 | 7.75% | 7.90% | 0.0634 | 0.0319 |
| TF | v0.5.0 bulk | 0.6154 | 9.50% | 2.04% | 0.1071 | 0.0303 |
| TF | Metacell | 0.6418 | 11.00% | 3.46% | 0.0854 | 0.0308 |
| SIG | v0.3.0 + PR69 | 0.6490 | 20.25% | 2.55% | 0.0898 | 0.0298 |
| SIG | v0.5.0 bulk | 0.6373 | 23.00% | 1.80% | 0.1377 | 0.0294 |
| SIG | Metacell | 0.6642 | 22.50% | 5.64% | 0.0734 | 0.0309 |

### Conditional AUROC by screen

| Screen | Network | v0.3.0 + PR69 | Bulk | Metacell | Change vs bulk | Positives recovered by metacell |
|---|---|---:|---:|---:|---:|---:|
| cellpooledKD | TF | 0.5711 | 0.4610 | 0.5541 | +0.0931 | 107 / 5,682 |
| cellpooledKD | SIG | 0.6071 | 0.5822 | 0.5376 | -0.0446 | 2,526 / 43,801 |
| cellpooledKO | TF | 0.5308 | 0.5668 | 0.5464 | -0.0204 | 121 / 3,472 |
| cellpooledKO | SIG | 0.5689 | 0.4946 | 0.5249 | +0.0303 | 2,196 / 25,421 |
| conventionalKD | TF | 0.5866 | 0.6491 | 0.6676 | +0.0185 | 266 / 6,028 |
| conventionalKD | SIG | 0.6622 | 0.6613 | 0.7401 | +0.0788 | 1,854 / 44,041 |
| conventionalKO | TF | 0.6141 | 0.7848 | 0.7992 | +0.0145 | 73 / 1,803 |
| conventionalKO | SIG | 0.7576 | 0.8111 | 0.8542 | +0.0431 | 516 / 13,071 |

The two conventional screens averaged changes of +0.0165 for TF and +0.0609 for SIG. The pooled screens averaged +0.0363 and -0.0072, respectively. A higher conditional AUROC can coincide with lower conditional AUPRC because the set of retained edges changes.

The conventionalKD SIG score of **0.7401** is conditional. See [why it cannot be compared directly with scMINER Figure 6a](#reproducing-scminer-figure-6).

### How to read the metrics

An eligible prediction starts at a regulator with a qualifying perturbation in that screen and ends at a different gene in the expression matrix. Predictions from unassayed regulators contribute to network size but have no reference labels and do not enter the accuracy metrics.

- **Conditional AUROC** measures how often a reference-positive edge outranks a reference-negative edge among eligible predictions, with half credit for ties. We pool edges within a screen and rank by decreasing mutual information (MI).
- **Precision@100** is the positive fraction among the 100 highest-ranked eligible predictions. Ties at the cutoff share credit. **Positive coverage** is the fraction of all eligible reference positives that the network recovers.
- **AUPRC** uses non-interpolated average precision. The conditional version uses eligible predictions. The fixed-universe version includes every eligible source paired with every other retained gene and ties omitted pairs at the bottom.

## Network size and structure

The biggest increases occurred in pooled SIG networks. The metacell settings produced 23.6× as many edges as bulk in cellpooledKD and 26.7× as many in cellpooledKO. A larger graph has more opportunities to recover positives. The precision and coverage columns above should be read together.

| Screen | Network | Bulk edges | Metacell edges | Edge count ratio | Median targets per hub gene | Adjusted R² |
|---|---|---:|---:|---:|---:|---:|
| cellpooledKD | TF | 27,143 | 126,080 | 4.6× | 45 | 0.8130 |
| cellpooledKD | SIG | 123,279 | 2,905,808 | 23.6× | 438 | 0.7678 |
| cellpooledKO | TF | 28,185 | 123,426 | 4.4× | 47 | 0.8242 |
| cellpooledKO | SIG | 101,104 | 2,695,915 | 26.7× | 422 | 0.7733 |
| conventionalKD | TF | 323,601 | 665,474 | 2.1× | 424 | 0.6867 |
| conventionalKD | SIG | 2,077,610 | 4,579,272 | 2.2× | 621 | 0.7157 |
| conventionalKO | TF | 304,120 | 555,740 | 1.8× | 318 | 0.7619 |
| conventionalKO | SIG | 1,553,773 | 2,842,187 | 1.8× | 368 | 0.7114 |

Edge counts cover the entire directed network. Medians and adjusted R² describe the metacell networks. Medians include requested regulators with zero targets. The scale-free fit uses incoming plus outgoing degree for genes with at least one edge. SJARACNe2 fits log frequency against log degree with one count added per positive integer degree bin. Adjusted R² is descriptive. A high value cannot establish a power law or regulatory accuracy.

## Data and reference construction

These four screens come from one THP-1 cell line. KD denotes knockdown, KO knockout and NT non-targeting controls. The names preserve the supplied screen labels. GEO describes cellpooledKD as guide-pooled KD.

| Screen | GEO sample | NT cells | SuperCell γ | Metacells | Sampled per run | Genes | Eligible TFs | Eligible SIGs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| cellpooledKD | [GSM6858450](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6858450) | 424 | 4 | 106 | 85 | 13,470 | 5 | 41 |
| cellpooledKO | [GSM6858448](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6858448) | 959 | 8 | 120 | 96 | 12,162 | 16 | 104 |
| conventionalKD | [GSM6858449](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6858449) | 2,467 | 20 | 123 | 99 | 17,041 | 37 | 273 |
| conventionalKO | [GSM6858447](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM6858447) | 4,710 | 20 | 236 | 189 | 15,627 | 22 | 184 |

**Inference.** Only NT cells contributed to network inference. We recovered counts, normalized using the original total RNA count, and transformed to log₂(CPM + 1). We dropped genes with zero expression across NT cells and averaged transformed expression within SuperCell groups (10 principal components, seed 12345). Smaller γ values for the pooled screens kept the 80% samples above the PCHIP minimum of 50 observations.

**Perturbation reference.** We required at least 20 single-guide cells before expression QC, self log fold change below −0.1 against NT, and a strict TF or SIG annotation. The inference lists also include dual-annotated regulators. We used stored normalized single-cell expression and scran 1.32.0 findMarkers to compare each perturbation with NT. A positive pair required absolute log fold change greater than 0.25. Self-pairs and genes absent from the inference matrix were excluded. All other eligible pairs were treated as negatives for scoring. Expression responses can be indirect.

**Low-cell sensitivity.** cellpooledKD contributed only five eligible TFs. Of its 106 metacells, 68 contained four or fewer cells. We retained this screen in the four-screen fit and examined the results after leaving it out. Its smaller control population is a plausible limitation, but the available comparisons do not isolate the cause.

## Selection and reproducibility

The [v0.3.0 + PR69 CPU baseline](https://github.com/jyyulab/SJARACNe/commit/e59973a1891672a14f06d7847545c53368f3066c) used 100 full-size bootstrap samples with replacement, affine MI cutoffs at p = 10⁻⁷, strict DPI before consensus and consensus p = 0.01. MI values were recorded to four decimals.

For [SJARACNe2 v0.5.0](https://github.com/adamdingliang/SJARACNe2/commit/6b65bb136424b4b2434d17727d50871539165f7d), we used CUDA on an RTX 3060, depth 40, PCHIP cutoffs and 80% sampling without replacement for seeds 1–100. The benchmark reused per-seed MI scores within each sweep. It averaged MI over supporting runs and applied DPI on the full consensus graph. The tolerance was min(0.30, offset + 0.05 × max(0, log₂(H/479))), where H is the number of reconstructed source rows. The resamples produce one network per setting.

The sweep reused the v0.5.0 scoring and pruning code in a separate benchmark program. It skipped correlation annotation and HTML output. We checked all 12 refinement settings against the release executable on a small test matrix. The 100 resamples contribute to one estimate per setting and do not constitute independent validation replicates.

1. The initial grid crossed p = 0.0005, 0.001, 0.002 or 0.005 with K = 5, 10, 15, 20 or 25 and offsets 0, 0.025, 0.05 or 0.10. That yielded 80 settings per network type per screen.
2. After inspecting the initial results, we revised the selection metric. Mean fixed-universe AUPRC enrichment favored unpruned networks across all 80 matched settings in both panels. We retained DPI and required positive coverage at least as high as bulk on **each** screen. We then maximized mean conditional AUROC, breaking exact ties with mean precision at 100.
3. SIG reached the largest initial p-value. A final SIG sweep fixed K = 10 and crossed p = 0.005, 0.006, 0.0075 or 0.01 with offsets 0.0375, 0.05 or 0.075. Four repeated control networks reproduced their original edge scores and topology. The two sweeps covered 684 distinct post-DPI networks across the four screens.

The final SIG refinement raised mean conditional AUROC from 0.66232 (p = 0.005, K = 10, offset = 0.05) to 0.66419, a gain of 0.00187. The selected p-value and offset were both at the upper end of the refinement grid.

41 of 80 TF and 8 of 12 final SIG settings passed the coverage requirement. The best and second-best settings differed by 0.00184 and 0.00058 in mean conditional AUROC, respectively. Across the four leave-one-screen-out selections, the chosen settings ranked first in 1/4 TF fits and 2/4 SIG fits. These small differences do not establish a unique optimum.

| Network | Four-screen choice (p / K / offset) | Choice excluding cellpooledKD |
|---|---|---|
| TF | 0.002 / 10 / 0.05 | 0.002 / 5 / 0.025 |
| SIG | 0.01 / 10 / 0.075 | 0.01 / 10 / 0.075 |

## Reproducing scMINER Figure 6

For the conventionalKD signaling network, [scMINER Figure 6a](https://www.nature.com/articles/s41467-025-59620-6#Fig6) reports an AUROC of **0.75**. We obtained **0.6441** when we applied the authors’ scoring procedure to our reconstructed SJARACNe v0.3.0 + PR69 network. We could not isolate the cause of the gap.

**Which edges count?** Following the [authors’ ROC script](https://github.com/jyyulab/scMINER_analysis/blob/c39f0aaffc22be81ae425adf9e7617504ae9ee33/network_inference/CROP_Seq_GRN_evaluation/Yao_Regev_Cleary/DE_plot_ROC.Rmd#L88-L101), we ranked all 939,364 predicted SIG edges, assigned separate ranks to ties and treated pairs absent from the response list as negatives. Our conditional AUROC of **0.6622** used only the 43,356 predictions from eligible perturbed SIGs and gave ties half credit. Both calculations included the same 913 positive edges.

**Which genes define the reference?** The [differential expression script](https://github.com/jyyulab/scMINER_analysis/blob/c39f0aaffc22be81ae425adf9e7617504ae9ee33/network_inference/CROP_Seq_GRN_evaluation/Yao_Regev_Cleary/DE_compute.Rmd#L39-L74) loads a preselected gene list from `filt_targets_results.Rdata`. That list was unavailable to us. We recovered **273 eligible SIGs** compared with **294** in the paper. The original list, response labels and ranked predictions would let us isolate where the results diverge.

**What matched?** Normalization affects which genes pass the response threshold. We switched from the earlier log₂(CPM + 1) calculation to the normalized expression stored in the filtered RDS files for differential expression. With the published IFNGR2 predictions, we reproduced **25 positive targets out of 188** and the Figure 6e ROC curve (AUROC **0.8086**, reported as **0.81**). This verifies the scoring for one regulator.

## Independent validation

THP-1 tuning is closed. Both parameter sets are frozen for evaluation on six additional Perturb-seq datasets. We plan to compare bulk and metacell settings on identical metacells and reference labels within each dataset. We will report paired changes in conditional AUROC, precision at 100, positive coverage, AUPRC and network size separately for TF and SIG, identifying low-cell-count cases explicitly.
