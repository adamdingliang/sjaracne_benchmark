# Accuracy methods and data

[Prediction accuracy](README.md) · [Datasets](../../docs/datasets.md) · [Study archive](../../docs/archive.md)

## Which workflows are compared?

The historical reference is [SJARACNe v0.3.0 + PR69](https://github.com/jyyulab/SJARACNe/commit/e59973a1891672a14f06d7847545c53368f3066c) on CPU. BRCA100 reused `12113fbc`, which has the same `SJARACNe` source tree. The [original comparison](../legacy_vs_sjaracne2_2026-11-09/README.md) records that exception. The newer analyses used [SJARACNe2 v0.5.0](https://github.com/adamdingliang/SJARACNe2/commit/6b65bb136424b4b2434d17727d50871539165f7d) with CUDA. Both used 100 resamples at partition depth 40.

| Setting | PR69 | SJARACNe2 |
| --- | --- | --- |
| Sampling | Full size with replacement | 80% without replacement |
| MI cutoff | Affine calibration, p = 10⁻⁷ | PCHIP calibration with p below |
| Consensus | Probability cutoff of 10⁻⁵ on DREAM and bulk, 0.01 on metacells | Retain pairs supported in at least K runs, average MI over those runs |
| Data processing inequality (DPI) | Strict pruning in each run | Dynamic pruning after consensus |

For SJARACNe2 the tolerance is `min(0.30, offset + 0.05 × max(0, log₂(H / 479)))`, where H counts reconstructed source rows. A larger offset allows more candidate edges to survive pruning. The comparison changes several scientific settings at once. [CPU and CUDA agreement](../computational_performance/cuda.md) is a separate test.

| Data and panel | Evaluated p / K / offset | Other settings recorded |
| --- | --- | --- |
| DREAM and bulk TF | 0.001 / 15 / 0.05 | v0.5.0 default 0.001 / 20 / 0.025 |
| Bulk SIG | 0.001 / 15 / 0.05 | v0.5.0 default 0.0005 / 20 / 0.025 |
| Metacell TF | 0.005 / 10 / 0.05 | December 19 profile 0.002 / 10 / 0.05 |
| Metacell SIG | 0.01 / 10 / 0.075 | Alternative 0.005 / 10 / 0.05 |

We retained the [original December 19 SIG profile](../thp1_perturbseq/metacell_2026-12-19/README.md) and used the revised TF profile. The [parameter review](selection.md) explains why we accepted a larger SIG median than the screening rule allowed. We reviewed the donor results before that decision. Performance on those screens is exploratory.

The tuning studies reused per-resample MI scores when varying support and DPI. The bulk sweeps used specialized collectors linked to v0.5.0 CUDA code. Four DREAM checks matched the standard workflow on N1 and A100 network 1, each at two settings. The bulk SIG check used a BRCA100 subset. The parameter sweeps measure network outcomes. See [computational performance](../computational_performance/README.md) for end-to-end timings.

## Which edges count?

An edge is an ordered source–target pair. Self-pairs are excluded. DREAM uses the [challenge-specific reference](dream.md). In [THP-1](thp1.md) and the [follow-up screens](perturbseq_validation.md), an eligible source is a perturbed gene meeting that screen's cell-count, response and annotation rules. Any other retained gene is a possible target. Within this set, responses above the defined threshold are positives. Other eligible pairs count as negatives for scoring. A transcript-level response can be indirect, and a weak response does not rule out regulation.

For example, a prediction from a TF that was never perturbed contributes to network size. It cannot count as a false positive in the Perturb-seq evaluation. A labeled response from an eligible TF counts as a false negative if the method missed it.

- **F1** = 2 × hits / (eligible predictions + reference positives). Precision divides hits by eligible predictions. Recall, also called positive coverage, divides hits by all eligible reference positives. F1 ignores MI order.
- **Conditional AUROC** compares a positive with a negative drawn from the eligible predictions of one method. Higher MI wins and a tie earns half credit. The two methods may rank different sets. **Shared-edge AUROC** repeats the comparison on their intersection.
- **Average precision** sums precision weighted by each increase in recall, grouping tied scores. The conditional calculation uses eligible predictions alone. Fixed-universe metrics put all missing eligible predictions in one tie below the retained edges. PR69's stored four-decimal scores keep their ties.
- **Precision at 100** uses the highest MI predictions across eligible sources. For **matched precision** we take the smaller of the two target counts separately for each eligible hub, select that many predictions from each method and pool the resulting counts within a screen. Ties at either cutoff contribute fractional hits.

For DREAM, average the five networks within each Systems Genetics group, then give each of the six groups equal weight. For Perturb-seq, compute each metric within a screen, then take the unweighted mean by panel within THP-1 or the donor series. These are descriptive comparisons. The two screens per donor are paired.

## Network structure

The median counts unique outgoing targets over **all requested hubs**, including zeros. The size summaries also give fractions below 20 and above 1,000 targets. These thresholds illustrate how spread out the regulon sizes are. No downstream activity inference was performed.

For adjusted scale-free R², count incoming plus outgoing edges for every incident gene. Regress log frequency on log degree for every integer degree from one to the maximum, adding one count per bin before taking logs. This includes empty bins and excludes isolated nodes. R² describes the fit and depends on network size and density.

## Rebuild the comparison

Run these commands from the repository root with Python 3.10+ and Matplotlib for figure generation.

```sh
python benchmarks/prediction_accuracy/build.py --check
python benchmarks/prediction_accuracy/selection/rerank.py --check
python benchmarks/prediction_accuracy/build.py
```

The checks recompute F1, precision and recall from counts, check that reference totals agree across methods and compare the [summary](data/summary.tsv) with the source tables. Figure generation reads saved AUROCs and degree fits. Recomputing individual MI rankings requires the underlying scored networks and labels, which are external to the summary tables.

| Data | Contents |
| --- | --- |
| [DREAM](data/dream.tsv) | December 21 bulk TF study. Per-network scores, fixed-universe `auroc` and `average_precision`, [80 settings](data/dream_rankings.tsv) and [omission checks](data/dream_held_out.tsv). |
| [Bulk](data/bulk.tsv) | December 21–22 transfer checks. `main` and `repeat` are seeds 1–100 and 101–200 for SJARACNe2. Each Jaccard value describes both blocks. |
| [Metacells](data/metacell.tsv) | December 25 comparison. Two methods for each panel on ten screens, with edge counts, reference totals, size distributions and matched comparisons. |
| [December 19 profiles](data/dec19.tsv) | The earlier TF setting and the original SIG setting. The figure checks verify all ten SIG rows against these archived measurements. |
| [Alternative SIG profile](data/sig_alternative.tsv) | Results for the same ten screens when SIG used the TF parameters. This table preserves the earlier comparison. |

In the tables `PR69` is the historical reference, `released` denotes the original v0.5.0 defaults and `evaluated` identifies the settings in the main figures. The metacell columns `p`, `k` and `dpi_offset` record the MI threshold, minimum support and dynamic DPI offset. `NA` marks unavailable or inapplicable metrics. Shared-edge and matched-count metrics depend on both networks. We recomputed them for both methods when we changed the SIG comparison.
