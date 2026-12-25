# Algorithm development

[Prediction accuracy](../benchmarks/prediction_accuracy/README.md) · [Datasets](datasets.md) · [Engineering](engineering.md) · [Study archive](archive.md)

These studies explain how the workflow evolved. Compare alternatives within
each study before drawing conclusions across dates. The sampling scheme,
mutual information (MI) cutoff and order of pruning changed over time.

## Sampling and MI thresholds

| Question | Where to look |
| --- | --- |
| How do repeated observations affect adaptive partitioning? | The [sampling study](../engine_performance/without_replacement_sampling/README.md) examines duplicate observations and fixed-size sampling without replacement. The [THP-1 raw MI study](../benchmarks/thp1_perturbseq/raw_mi/README.md) records response ranking before final network construction. |
| How was the cutoff chosen? | The [broad-grid calibration](../benchmarks/apmi_null_m_sweep/broad_grid_10m/README.md) used independent ranks at 200 sample sizes. PCHIP interpolates empirical MI quantiles across the grid. |
| What alternatives were tested? | The [calibration sequence](../benchmarks/apmi_null_m_sweep/README.md) compares tail fits, quadratic surfaces and interpolation. The [exploratory tail study](../benchmarks/apmi_null_gpd_exploratory/README.md) preserves earlier work. |

The selected surface met the 10% observed-error target in 6,599 of 6,600
moderate checks. The stricter simultaneous intervals left part of the grid
unconfirmed. These checks measure the cutoff under independence. They cannot
establish a biological false discovery rate.

## Consensus and pruning

The support threshold K counts resamples that retain an edge. The data
processing inequality (DPI) guides pruning of possible indirect edges.
The order matters because each resample and the consensus network can
contain different sets of competing edges.

1. The [BRCA100 studies](../benchmarks/brca100_studies/README.md) varied the MI
   cutoff, recurrence threshold and hub panel. The [hub-panel notes](../benchmarks/brca100_studies/hub_dpi_notes.md)
   explain how the available regulators affect pruning.
2. The [DPI studies](benchmark_summaries/README.md) compared fixed, dynamic
   and disabled pruning on individual resamples. [DREAM](benchmark_summaries/dream5_dpi.md)
   measures reference recovery. [BRCA100 and LUAD100](benchmark_summaries/common_tf_sig_sources.md)
   measure target consistency for shared sources. The [combined interpretation](benchmark_summaries/bulk_dpi_modes.md)
   reuses those observations.
3. The [consensus-order study](../benchmarks/consensus_before_dpi/README.md)
   compared five methods on 18 DREAM settings. It tested pruning after
   consensus and included an earlier bulk analysis. The [subsequent native batch](../benchmarks/native_bulk_2026-11-09/README.md)
   records TF and SIG results for three bulk cohorts at offset 0.025.

For the parameter settings behind the comparison figures, use the
[accuracy methods](../benchmarks/prediction_accuracy/methods.md).
