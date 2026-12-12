# LUAD517 comparison: four SJARACNe versions

The whole-workflow comparison covers three four-worker CPU runs and one single-GPU RTX 3060 run. The LUAD517 TF inputs contain 29,841 genes, 517 profiles and 1,929 requested hubs. The step comparison supplements the [original CPU report](../README.md).

## Whole workflows

| Version | Total wall time | Peak process-tree PSS |
| --- | --- | --- |
| 4cd8eae* | 25:09:09 | 6.178 GiB |
| v0.3.0 | 2:24:38 | 4.089 GiB |
| v0.4.0 | 1:31:55 | 2.219 GiB |
| SJARACNe2 CUDA (RTX 3060) | **0:18:45** | NA |

The RTX 3060 run took **1,124.97 s** under WSL2 and Sprocket 0.32.0. The expression and TF-list SHA-256 hashes and scientific settings match the v0.4.0 CPU run. The CUDA run used 100 subsamples of 80% without replacement, PCHIP at p = 0.001, K20, and consensus-first dynamic DPI with offset 0.025. It used in-memory consensus and batched CPU annotation, and the timing includes built-in network QC. The measured source was [SJARACNe2 `ea0c297`](https://github.com/adamdingliang/SJARACNe2/commit/ea0c29744c456ec6f050023d09a8d480590ca81c) with the [batched annotation change](https://github.com/adamdingliang/SJARACNe2/issues/36).

The observed v0.4.0 CPU-to-CUDA wall-time ratio was **4.90×**. The runs used different workflow revisions, worker counts and scratch locations. GNU time recorded **1.481 GiB** maximum host process RSS for the RTX run. Its process-tree PSS and GPU memory were unavailable.

### Original CPU workflow plots

![Total wall time for the three CPU runs](figures/whole_cli_wall_time.png)

![Peak process-tree PSS for the three CPU runs](figures/whole_workflow_peak_memory.png)

Both axes start at zero. Exact plotted CPU values are in [whole_workflows.tsv](whole_workflows.tsv).

`*` The original-commit workflow ran partly alongside MIBC372 on disjoint CPU allocations. Cache, memory bandwidth, package power and SSD remained shared. Its observations are retained without claiming an isolated cross-version speedup. Scientific defaults differ between releases, including sampling, MI calibration and consensus/DPI order.

## Step comparison

The plots compare **100 bootstraps** and **final network construction** for the three CPU runs. In `4cd8eae` and v0.3.0, each bootstrap computes MI and applies DPI; consensus and annotation follow. In v0.4.0, bootstraps compute MI only. The final step keeps edges supported by at least 20 bootstraps, averages MI over the supporting bootstraps, applies DPI and adds annotations.

Step times are approximate and may overlap. The DPI plot contains 100 bootstrap-level measurements for each older version and one consensus-level measurement for v0.4.0.

![Time by step](figures/step_durations.png)

![Peak memory by step](figures/step_peak_pss.png)

![MI and DPI calculation times](figures/native_internal_timers.png)

## Data and reproduction

[CPU workflow values](whole_workflows.tsv), [CPU step measurements](steps.tsv), [CPU MI/DPI timings](native_timers.tsv), [CPU measurement provenance](provenance.json), [Analysis script](build_steps.py)

CPU plots are available as PNG, PDF and SVG in [figures/](figures/). Rebuild the CPU report in a separate output directory:

```powershell
python build_steps.py --raw-root E:/GitHub/local_runs/sjaracne_performance_20261110/three_versions --output-dir E:/GitHub/local_runs/sjaracne_performance_20261110/three_versions/cpu_step_report
```
