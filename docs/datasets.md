# Benchmark datasets

[Prediction accuracy](../benchmarks/prediction_accuracy/README.md) · [Computational performance](../benchmarks/computational_performance/README.md) · [Data access and checks](reproducibility.md)

The reference determines what a comparison can show. DREAM provides directed
edge labels, Perturb-seq measures responses to perturbations, and the bulk
tumor cohorts support network and runtime comparisons. Repeated studies on
the same cohort count as one source of evidence.

## DREAM

| Dataset and input guide | What the reference covers |
| --- | --- |
| [Network 1](../benchmarks/dream5_network1/README.md) | A simulated expression dataset with its directed generating network. |
| [Network 3](../benchmarks/dream5_network3/README.md) | *E. coli* expression with an incomplete reference based on strong evidence in RegulonDB. |
| [Network 4](../benchmarks/dream5_network4/README.md) | Yeast expression with an incomplete reference based on binding and conservation. |
| [Systems Genetics A](../benchmarks/dream5_systems_genetics_a/README.md) | Fifteen distinct simulated networks of 1,000 genes each. Five networks have 100 samples, five have 300 and five have 999. |

The [18 DREAM comparisons](../benchmarks/prediction_accuracy/dream.md)
use expression alone. Systems Genetics A also supplies genotypes. Both
topology and sample size change across its groups, so their differences
cannot isolate the effect of sample size. In the empirical networks,
an unrecorded edge may still be real.

## Bulk tumors

| Cohort | How it was used |
| --- | --- |
| [BRCA100](BULK_DATASETS.md#brca100) | One 100-profile dataset reused across [parameter and hub-panel studies](../benchmarks/brca100_studies/README.md). |
| [TCGA-LUAD](BULK_DATASETS.md#tcga-luad) | The [hub-panel study](benchmark_summaries/common_tf_sig_sources.md) used LUAD100. The full workflow comparisons used LUAD517. |
| [TCGA-BLCA](BULK_DATASETS.md#tcga-blca) | BLCA406 contains 406 primary tumors. MIBC372 is a separate cohort. |

The [bulk comparisons](../benchmarks/prediction_accuracy/bulk.md)
describe targets per hub and network structure. These cohorts lack a
reference that could establish edge-level precision or recall.

## Perturb-seq

- **[THP-1](../benchmarks/prediction_accuracy/thp1.md)** covers four screens
  from one cell line. The analysis builds metacells from non-targeting controls
  and evaluates predictions against perturbation responses. All four screens
  informed parameter selection.
- **[Six additional datasets](../benchmarks/prediction_accuracy/perturbseq_validation.md)**
  test how well the metacell settings transfer. Read the results by screen and
  network type because the set of assayed regulators limits what can be scored.

Read [cellpooledKD](../benchmarks/thp1_perturbseq/metacell_2026-12-19/README.md)
separately as a low-cell-count check. Its 424 control cells yielded 106
metacells, with just 5 eligible transcription factors and 41 eligible signaling
regulators. A perturbation response can reflect an indirect effect in any screen.
