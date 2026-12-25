# Computational performance on TCGA LUAD517

[Benchmark home](../../README.md) · [Prediction accuracy](../prediction_accuracy/README.md) · [Methods and data](methods.md#luad517-comparison)

**The historical SJARACNe workflow took 25 hours 9 minutes. SJARACNe2 v0.5.0 took 40 minutes 40 seconds on CPU and 18 minutes 45 seconds on an RTX 3060.** The two v0.5.0 networks differed by six directed edges.

All five workflows used the same 517 tumor profiles, 29,841 genes and 1,929 requested transcription factors (TFs). Each run included 100 resamples, consensus, pruning and network annotation.

## Primary results

| Workflow | Resources | Wall time | Peak host RSS¹ | Directed edges | Differences vs v0.5.0 CPU² |
| --- | --- | ---: | ---: | ---: | ---: |
| SJARACNe 0.2.1 (`4cd8eae`) | 4 CPU workers | 25h 09m 09s | 2.972 GiB | 442,965 | 368,385 |
| SJARACNe v0.3.0 | 4 CPU workers | 2h 24m 38s | 3.803 GiB | 442,965 | 368,385 |
| SJARACNe2 v0.4.0 | 4 CPU workers | 1h 31m 55s | 0.900 GiB | 272,586 | 0 |
| SJARACNe2 v0.5.0 CPU | 12 CPU workers | 40m 39.77s | 6.412 GiB | 272,586 | Reference |
| SJARACNe2 v0.5.0 CUDA | 1 RTX 3060 | 18m 44.97s | 1.481 GiB | 272,588 | 6 |

¹ Largest individual process. ² Directed edges present in exactly one of the two networks.

The historical build reported version 0.2.1 and ran [18 commits after the tag](cpu.md#which-version-ran-on-luad517). The two v0.5.0 rows use [release-validation builds](cuda.md). The v0.3.0 timing uses the original release. The [accuracy report](../prediction_accuracy/README.md) uses v0.3.0 + PR69 as its reference.

## Wall time

![LUAD517 workflow times, from 25 hours 9 minutes for the historical build to 18 minutes 45 seconds for v0.5.0 CUDA](figures/wall_time.png)

The v0.5.0 CPU run took **2.17 times as long** as the CUDA run. This comparison describes observed end-to-end times. Each workflow ran once. Worker counts, scratch locations and software changed, and the historical build and v0.5.0 CPU each overlapped another job.

## Peak memory

![Peak host memory of the largest process on LUAD517 ranged from 0.900 GiB for v0.4.0 to 6.412 GiB for v0.5.0 CPU](figures/peak_memory.png)

GNU time recorded the maximum resident set size (RSS) of the largest process in each run. This is the only memory measure available for all five workflows. It excludes GPU memory and cannot tell us how much RAM all workers used together. The [historical CPU measurements](cpu.md#four-worker-history) include whole-workflow memory for the first three runs.

## Directed edge differences

![Pairwise LUAD517 edge differences across five workflows. Both legacy versions agree exactly, as do v0.4.0 and v0.5.0 CPU. CUDA differs from each SJARACNe2 CPU network by six edges.](figures/edge_differences.png)

- **SJARACNe 0.2.1 and v0.3.0** produced identical annotated networks.
- **v0.3.0 and v0.4.0** shared 173,583 edges. Another 269,382 appeared only in v0.3.0 and 99,003 only in v0.4.0. The transition changed sampling, MI thresholds, consensus and pruning order.
- **v0.4.0 and v0.5.0 CPU** produced identical directed edges and mutual information (MI) scores.
- **v0.5.0 CPU and CUDA** shared 272,584 edges. Two appeared only on CPU and four only on CUDA, giving **99.9978% Jaccard overlap**.

LUAD517 has no reference network here. These differences measure agreement between workflows. They cannot establish which edges are biologically correct.

[All ten pairwise comparisons](luad_edges.tsv) · [Workflow measurements](workflows.tsv) · [LUAD517 step timings](../performance_three_versions_2026-11-10/steps/README.md#luad517-step-comparison) · [Reproduction instructions](methods.md#luad517-comparison)
