# Study archive

[Benchmark home](../README.md) · [Prediction accuracy](../benchmarks/prediction_accuracy/README.md) · [Computational performance](../benchmarks/computational_performance/README.md)

Use these records to trace a published number to its original settings,
tables and figures. Each record keeps the source revisions, definitions and
status at the time of the study. A reference to “current defaults” or planned
work in a dated report applies to that date.

## Earlier comparison reports

| Study | Original reports | Reading note |
| --- | --- | --- |
| DREAM and bulk, November 2026 | [Full comparison](../benchmarks/legacy_vs_sjaracne2_2026-11-09/README.md) · [Bar plots](../benchmarks/legacy_vs_sjaracne2_2026-11-09/bars/README.md) · [ROC figures](../benchmarks/legacy_vs_sjaracne2_2026-11-09/roc/README.md) | These DREAM ROC curves give missing eligible pairs a score of zero. Conditional AUROC evaluates only retained, scorable edges. |
| Workflow performance | [Original CPU study](../benchmarks/performance_three_versions_2026-11-10/README.md) · [CPU and CUDA timings](../benchmarks/performance_three_versions_2026-11-10/steps/README.md) | Includes the original step breakdown, hardware, worker counts and memory definitions. |
| THP-1, December 2026 | [Four-screen comparison](../benchmarks/thp1_perturbseq/metacell_2026-12-19/README.md) | Documents the parameters selected on THP-1 and the differences from the published scMINER analysis. |

## Study records by topic

The [dataset guide](datasets.md), [algorithm studies](algorithm_development.md),
[engineering studies](engineering.md) and [reproducibility guide](reproducibility.md)
explain how the studies fit together. Expand a topic for the earlier plans,
scoring checks and preserved copies of the protocols used by the runners.

<details>
<summary>DREAM sampling, pruning and bulk comparisons</summary>

- [Network 3 pilot plan](../benchmarks/dream5_network3/results_2026-10-15_pilot3/provenance/PLAN_2026-10-15.md) and [generated scoring report](../benchmarks/dream5_network3/results_2026-10-15_pilot3/provenance/generated_score_REPORT.md)
- [DPI evidence packages](../benchmarks/dpi_epsilon_summaries/README.md), including [DREAM recovery](../benchmarks/dpi_epsilon_summaries/evidence/dream5_stage1/README.md) and [matched controls](../benchmarks/dpi_epsilon_summaries/evidence/dream5_controls/README.md)
- [Consensus order](../benchmarks/consensus_before_dpi/README.md) and the later [native bulk comparison](../benchmarks/native_bulk_2026-11-09/README.md)

</details>

<details>
<summary>BRCA100 parameter studies and network quality checks</summary>

The [BRCA100 study guide](../benchmarks/brca100_studies/README.md) places the
following records in chronological order.

| Study | Supporting records |
| --- | --- |
| MI threshold | [Sweep](../benchmarks/brca100_pr67_threshold_sweep/README.md) · [Analysis specification](../benchmarks/brca100_pr67_threshold_sweep/README_ANALYSIS.md) |
| Recurrence | [Representative NetBID2 checks](../benchmarks/brca100_consensus_recurrence_sweep/representative_netbid2_qc/README.md) |
| Hub panels and DPI | [Pilot](../benchmarks/brca100_hub_size_dpi_pilot/README.md) · [Evidence package](../benchmarks/brca100_hub_size_dpi_pilot/results_2026-08-25/README.md) · [Report](../benchmarks/brca100_hub_size_dpi_pilot/results_2026-08-25/REPORT.md) · [DPI witness screen](../benchmarks/brca100_kdpi_witness_screen/README.md) |
| PCHIP cutoffs | [Network checks](../benchmarks/brca100_pchip_refresh/results_2026-10-17/README.md) · [Run protocol](../benchmarks/brca100_pchip_refresh/results_2026-10-17/provenance/native/source/PROTOCOL.md) · [K = 6 recurrence protocol](../benchmarks/brca100_pchip_recurrence/results_2026-10-18/provenance/sources/PROTOCOL.md) |

</details>

<details>
<summary>THP-1 reconstruction and scoring populations</summary>

The [October walkthrough](../benchmarks/thp1_perturbseq/README.md) describes
the reconstructed reference. The [100-pair package](../benchmarks/thp1_perturbseq/raw_mi/results_2026-10-15_full100/README.md)
and [raw MI report](../benchmarks/thp1_perturbseq/raw_mi/results_2026-10-15_full100/REPORT.md)
evaluate rankings before significance filtering, pruning and consensus.

| Evaluation | October 12 records | October 13 scoring package |
| --- | --- | --- |
| Three scoring populations | [Comparison](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/three_populations_20261012/REPORT.md) | [Comparison](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/sampling_scoring_20261013/three_populations/REPORT.md) |
| Eligible regulators | [Early precision ratio](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/eligible_epr_20261012/REPORT.md) · [Figure 6a-style plots](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/eligible_fig6a_20261012/README.md) | [Early precision ratio](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/sampling_scoring_20261013/eligible_epr/REPORT.md) |
| Fixed universe | [ROC](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/fixed_universe_20261012_verified/REPORT.md) | [ROC](../benchmarks/thp1_perturbseq/evidence/author_reconstruction_20261011/sampling_scoring_20261013/fixed_universe/REPORT.md) |

</details>

<details>
<summary>AP-MI cutoff calibration</summary>

- [Calibration sequence](../benchmarks/apmi_null_m_sweep/README.md) and [earlier tail fits](../benchmarks/apmi_null_gpd_exploratory/README.md)
- Exact sample sizes with [5 million](../benchmarks/apmi_null_m_sweep/results_2026-10-15/REPORT.md) and [10 million](../benchmarks/apmi_null_m_sweep/expanded_10m/results_2026-10-15/REPORT.md) draws per fitting and validation stream
- Archived plans for [smooth cutoff feasibility](../benchmarks/apmi_null_m_sweep/smooth_feasibility/results_2026-10-15/execution_code/PLAN.md) and [probability grid refinement](../benchmarks/apmi_null_m_sweep/p_axis_refinement/results_2026-10-15/execution_code/benchmarks/apmi_null_m_sweep/p_axis_refinement/PLAN.md)
- [Broad-grid PCHIP results](../benchmarks/apmi_null_m_sweep/broad_grid_10m/README.md)

</details>

<details>
<summary>Engine and regression evidence</summary>

- [Engine timing and sampling archive](../engine_performance/README.md)
- [Minimum recurrence](../validation/pr3_minimum_recurrence_2026-10-18/README.md) and [merge evidence](../validation/pr3_minimum_recurrence_2026-10-18/MERGE_EVIDENCE.md)
- [DPI diagnostics](../validation/pr4_dpi_diagnostics_2026-10-19/VALIDATION.md) and [regression results](../validation/pr4_dpi_diagnostics_2026-10-19/regression_b469fb9/RESULTS.md)

</details>
