# Reproducibility and repository checks

[Prediction accuracy](../benchmarks/prediction_accuracy/README.md) · [Computational performance](../benchmarks/computational_performance/README.md) · [Study archive](archive.md)

## Trace a result

1. Choose the comparison in the [accuracy methods](../benchmarks/prediction_accuracy/methods.md)
   or [performance methods](../benchmarks/computational_performance/methods.md).
   Record the engine commit and parameters. Package version strings alone
   can identify more than one revision.
2. Match the [dataset](datasets.md), expression matrix, requested hubs
   and reference. Check available hashes against the study's manifest.
   Different subsets of the same cohort can have different labels and sizes.
3. Follow the study's scoring or timing protocol. For accuracy, check which
   pairs enter the denominator and how missing predictions are handled.
   For performance, check worker count, hardware, scratch location, timed
   steps and memory measurement.

## Inputs and reuse

The [data policy](DATA.md) identifies bundled files and external archives.
DREAM5 Networks 1 and 3 include source bundles. See the acquisition checks for
[Network 4](../validation/dream5_data_2026-11-07/README.md) and
[Systems Genetics A](../validation/sysgena_inputs_2026-11-07/README.md)
before preparing those external inputs. Large expression matrices, native
graphs and software environments generally remain outside Git.

Use the [licensing guide](LICENSING.md) for source notices, dataset-specific
terms and the [original SJARACNe license](../provenance/licenses/SJARACNe_LICENSE.md).
Keep raw inputs and new run outputs outside the archived evidence. The
[TCGA-LUAD utility](../benchmarks/tcga_luad_download/README.md) documents
cohort acquisition and [bulk definitions](BULK_DATASETS.md) distinguish
the subsets used by the studies.

## Check the current reports

From the repository root, use Python 3.10 or newer to verify the accuracy
summaries and the THP-1 ranking. These checks read the published tables.

```sh
python benchmarks/prediction_accuracy/build.py --check
python benchmarks/prediction_accuracy/selection/rerank.py --check
```

With Matplotlib 3.7 or newer, run the following to regenerate all five figures
from the tables. The first command also refreshes the accuracy summary.

```sh
python benchmarks/prediction_accuracy/build.py
python benchmarks/computational_performance/plot.py
```

## Check the archived files

Run these commands from the repository root in a Git checkout with Python.
They verify imported files and test the verifiers without downloading data
or launching network inference.

```powershell
python scripts/verify_migration.py
python scripts/verify_engine_archive.py
python scripts/check_benchmarks.py --group migration
```

Passing these checks establishes archive integrity within the manifests'
scope. Reproducing a scientific result still requires the study inputs and
engine revision. The [validation record](VALIDATION.md) describes test
coverage and skipped cases. The separate [LUAD test history](LUAD_CONSOLIDATION.md)
records a known failure when a gene-model comment is missing.

## Historical environments

The [migration record](MIGRATION.md) and [source cleanup history](SOURCE_CLEANUP.md)
identify the original repositories and snapshots. Paths in archived commands
refer to the original workstations. See [BRCA100 compatibility](BRCA100_COMPATIBILITY.md)
for scripts that depend on external engine fixtures. Use the
[SJARACNe2 repository](https://github.com/adamdingliang/SJARACNe2)
for installation instructions.
