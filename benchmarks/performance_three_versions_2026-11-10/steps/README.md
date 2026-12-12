# SJARACNe workflow performance on LUAD517 and BLCA406

The LUAD517 whole-workflow comparison covers three four-worker CPU runs and one single-GPU RTX 3060 run. The LUAD517 TF inputs contain 29,841 genes, 517 profiles and 1,929 requested hubs. The step comparison supplements the [original CPU report](../README.md).

## LUAD517 whole workflows

| Version | Total wall time | Peak process-tree PSS |
| --- | --- | --- |
| 4cd8eae* | 25:09:09 | 6.178 GiB |
| v0.3.0 | 2:24:38 | 4.089 GiB |
| v0.4.0 | 1:31:55 | 2.219 GiB |
| SJARACNe2 CUDA (RTX 3060) | **0:18:45** | NA |

The RTX 3060 run took **1,124.97 s** under WSL2 and Sprocket 0.32.0. The expression and TF-list SHA-256 hashes and scientific settings match the v0.4.0 CPU run. The CUDA run used 100 subsamples of 80% without replacement, PCHIP at p = 0.001, K20, and consensus-first dynamic DPI with offset 0.025. It used in-memory consensus and batched CPU annotation, and the timing includes built-in network QC. The measured source was [SJARACNe2 `ea0c297`](https://github.com/adamdingliang/SJARACNe2/commit/ea0c29744c456ec6f050023d09a8d480590ca81c) with the [batched annotation change](https://github.com/adamdingliang/SJARACNe2/issues/36).

The observed v0.4.0 CPU-to-CUDA wall-time ratio was **4.90×**. The runs used different workflow revisions, worker counts and scratch locations. GNU time recorded **1.481 GiB** maximum host process RSS for the RTX run. Its process-tree PSS and GPU memory were unavailable.

`*` The original-commit workflow ran partly alongside MIBC372 on disjoint CPU allocations. Cache, memory bandwidth, package power and SSD remained shared. Its observations are retained without claiming an isolated cross-version speedup. Scientific defaults differ between releases, including sampling, MI calibration and consensus/DPI order.

## BLCA406 whole workflows

The BLCA406 TF runs used WSL2 and Sprocket 0.32.0 with the validated `5ae8c07` source included in v0.5.0. The input hashes and scientific settings matched across the three runs. Each run used 100 resamples of 80% without replacement, PCHIP at p = 0.001, depth 40, K20, consensus-first dynamic DPI with offset 0.025, in-memory consensus, and batched annotation. All three used WSL-native scratch. The laptop used `--memory "15 GiB"` to fit its WSL memory limit. [Validated source](https://github.com/adamdingliang/SJARACNe2/commit/5ae8c0751c096e8c579d27a26ff97626c2738284) · [v0.5.0 release](https://github.com/adamdingliang/SJARACNe2/releases/tag/v0.5.0)

| Backend | Parallelism | End-to-end wall time | Peak host memory | Peak GPU VRAM |
| --- | --- | ---: | --- | ---: |
| Desktop CPU | 12 resample workers | 29m 57.94s | 5.355 GiB process RSS | N/A |
| Desktop RTX 3060 | 1 GPU | 18m 07.57s | 1.344 GiB process RSS | Unmeasured |
| RTX 5070 Laptop GPU | 1 GPU | **8m 15.7s** | 1.58 GiB process-tree PSS | 190 MiB |

The desktop CPU-to-RTX 3060 wall-time ratio was **1.65×**. CUDA wall time was **54.4% lower on the laptop (2.19× wall-time ratio)** across the two hosts. The desktop CUDA run overlapped the LUAD517 CPU validation. Desktop host memory is GNU time’s peak single-process RSS. Laptop host memory is the peak sampled sum of process-tree PSS, and laptop VRAM is the peak device-wide sample. Both laptop measurements used one-second sampling.

The two CUDA runs produced byte-identical edge and annotated network files with **267,566 directed edges**. The CPU and CUDA edge sets shared 267,563 edges, with three unique to each backend. The maximum absolute MI difference on shared edges was 0.0007076. [CUDA workflow validation](https://github.com/adamdingliang/SJARACNe2/blob/v0.5.0/SJARACNe/wdl/README.md#cuda-inference)

## Whole-workflow figures

Each bar in the wall-time figure is one measured CPU or CUDA workflow. The LUAD517 axis is in hours and the BLCA406 axis is in minutes. The labels show the measured time as hours, minutes, and seconds.

![End-to-end CPU and CUDA wall time on LUAD517 and BLCA406](figures/whole_cpu_cuda_wall_time.png)

The host-memory panels report GNU time's peak single-process RSS and peak sampled process-tree PSS. The historical LUAD517 runs sampled PSS every 0.5 s. The laptop sampled PSS and device-wide VRAM every 1 s. [Historical CPU memory measurements](../README.md#overall-comparison)

![Peak CPU and CUDA host memory by measurement type, with laptop peak GPU VRAM](figures/whole_cpu_cuda_peak_memory.png)

## CPU–CUDA edge differences

Each bar counts directed source–target pairs found in only one final network after consensus and DPI. The Jaccard overlap was **99.9978%** for both cohorts. [Edge counts](cpu_cuda_edge_counts.tsv) · [v0.5.0 validation](https://github.com/adamdingliang/SJARACNe2/releases/tag/v0.5.0)

![LUAD517 had 2 CPU-only and 4 CUDA-only edges, and BLCA406 had 3 unique to each backend](figures/cpu_cuda_edge_differences.png)

## LUAD517 step comparison

The plots compare **100 bootstraps** and **final network construction** for the three CPU runs. In `4cd8eae` and v0.3.0, each bootstrap computes MI and applies DPI; consensus and annotation follow. In v0.4.0, bootstraps compute MI only. The final step keeps edges supported by at least 20 bootstraps, averages MI over the supporting bootstraps, applies DPI and adds annotations.

Step times are approximate and may overlap. The DPI plot contains 100 bootstrap-level measurements for each older version and one consensus-level measurement for v0.4.0.

![Time by step](figures/step_durations.png)

![Peak memory by step](figures/step_peak_pss.png)

![MI and DPI calculation times](figures/native_internal_timers.png)

## Data and reproduction

[Whole-workflow figure data](whole_workflow_cpu_cuda.tsv), [Historical CPU workflow values](whole_workflows.tsv), [CPU step measurements](steps.tsv), [CPU MI/DPI timings](native_timers.tsv), [CPU measurement provenance](provenance.json)

Figures are available as PNG, PDF and SVG in [figures/](figures/). Rebuild the whole-workflow and edge comparison figures from the saved measurements with `python plot_whole_workflows.py`.

Rebuild the historical CPU report in a separate output directory.

```powershell
python build_steps.py --raw-root E:/GitHub/local_runs/sjaracne_performance_20261110/three_versions --output-dir E:/GitHub/local_runs/sjaracne_performance_20261110/three_versions/cpu_step_report
```
