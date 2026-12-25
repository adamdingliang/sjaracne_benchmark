# Computational performance

[Benchmark index](../../README.md) · [Prediction accuracy](../prediction_accuracy/README.md)

## Main result

On the same small, sparse input, **SJARACNe 0.2.1 took 199.61 seconds**. SJARACNe2 v0.5.0 finished in **13.44 seconds on CPU** and **8.92 seconds on an RTX 3060**. That is a 14.9× and 22.4× speedup, respectively, on this input. Peak host memory was similar across all three runs.

| Sparse fixture | Parallelism | Elapsed | Peak host PSS |
| --- | --- | ---: | ---: |
| SJARACNe 0.2.1 | 4 workers | 199.61 s | 372.7 MiB |
| SJARACNe2 v0.5.0 CPU | 4 workers | 13.44 s | 376.5 MiB |
| SJARACNe2 v0.5.0 CUDA | 1 GPU | 8.92 s | 377.5 MiB |

Each workflow ran once on the same T-cell expression matrix with 100 resamples, 1,170 genes, 500 observations and 127 TFs. These timings cover different scientific procedures. SJARACNe returned 69 directed edges. SJARACNe2 used K = 15 and DPI offset 0.05 and retained 16 of those edges. The [methods](methods.md) document the CWL compatibility fix and a second clock that recorded 209.09 seconds for SJARACNe.

### Wall time

![Sparse fixture wall time in seconds and TCGA workflow times in minutes](figures/wall_time.png)

The TCGA runs used SJARACNe2 release-validation builds, 12 CPU workers or one GPU, K = 20 and DPI offset 0.025. The two runs marked `*` overlapped on the desktop. The laptop used another host. Neither cohort has a tagged SJARACNe 0.2.1 timing. The [older LUAD517 run](cpu.md) used a later commit and shared resources with another job.

### Peak memory

![Sampled process-tree PSS on the sparse fixture and peak single-process RSS on the desktop TCGA runs](figures/peak_memory.png)

The sparse fixture reports peak sampled host memory across the process tree (PSS). Desktop TCGA measurements cover the largest single process (RSS). The BLCA406 laptop run recorded 1.58 GiB of tree PSS and 190 MiB of device-wide GPU memory. Those samples use a different measurement method from desktop RSS.

### Do CPU and CUDA return the same edges?

![LUAD517 had two CPU-only and four CUDA-only edges. BLCA406 had three unique edges per backend.](figures/edge_differences.png)

SJARACNe2 returned the same 16 directed edges on the sparse fixture. On each TCGA cohort, **six directed edges** appeared in only one network, giving 99.9978% Jaccard overlap. The two GPUs produced byte-identical BLCA406 networks in both published formats. This measures agreement between backends. [Prediction accuracy](../prediction_accuracy/README.md) compares predictions with external references.

## Details

[CPU history and step timings](cpu.md) · [TCGA timings and edge counts](cuda.md) · [Methods and reproduction](methods.md) · [Workflow data](workflows.tsv) · [Engineering studies](../../docs/engineering.md)
