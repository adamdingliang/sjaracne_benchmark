# SJARACNe benchmarks

This repository compares [SJARACNe](https://github.com/jyyulab/SJARACNe) and
[SJARACNe2](https://github.com/adamdingliang/SJARACNe2). Each report opens
with the main figures and links to the individual studies, definitions and measurements.

## SJARACNe versus SJARACNe2

| Report | Main question | SJARACNe reference |
| --- | --- | --- |
| [Prediction accuracy](benchmarks/prediction_accuracy/README.md) | Which reference edges do the networks recover, how well do they rank them, and how large are the resulting regulons? | v0.3.0 + PR69 |
| [Computational performance](benchmarks/computational_performance/README.md) | How do five LUAD517 workflows compare on wall time, peak host memory and directed edges? | 0.2.1 build `4cd8eae` and v0.3.0 |

The accuracy report covers 18 DREAM networks, four THP-1 screens and six
follow-up Perturb-seq screens. Three bulk tumor cohorts provide network
structure checks. The performance report compares full workflows on the
same LUAD517 inputs, including SJARACNe2 v0.4.0 and v0.5.0 on CPU and
v0.5.0 on an RTX 3060.

<a id="benchmark-index"></a>
<a id="dream"></a>
<a id="bulk"></a>
<a id="single-cell"></a>
<a id="engineering-studies"></a>

## Methods and supporting studies

| Guide | What it covers |
| --- | --- |
| [Datasets and references](docs/datasets.md) | Inputs, reference labels and limits of each comparison. |
| [Algorithm development](docs/algorithm_development.md) | Sampling, MI calibration, consensus, DPI and parameter studies. |
| [Engineering](docs/engineering.md) | Runtime studies, native code, CPU and CUDA workflows. |

<a id="documentation"></a>
<a id="repository-checks"></a>

## Reproducibility

Use the [reproduction guide](docs/reproducibility.md) for data access,
licensing, integrity checks and known validation gaps. The
[study archive](docs/archive.md) indexes the original reports, including
earlier parameter sets and figures. Their paths and dated conclusions are preserved.
