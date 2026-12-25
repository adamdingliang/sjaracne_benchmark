# Engineering studies

[Computational performance](../benchmarks/computational_performance/README.md) · [Algorithm development](algorithm_development.md) · [Repository checks](reproducibility.md)

## Workflow measurements

The [CPU comparison](../benchmarks/computational_performance/cpu.md) covers
whole workflows. The [CUDA comparison](../benchmarks/computational_performance/cuda.md)
also checks whether the final networks agree. Use the
[measurement methods](../benchmarks/computational_performance/methods.md)
to match worker counts, hardware, storage and memory definitions.

| Original record | What it can establish |
| --- | --- |
| [Three CPU revisions](../benchmarks/performance_three_versions_2026-11-10/README.md) | Four-worker timings include workflow and scientific changes. Component replays and single-worker controls help explain the differences. |
| [LUAD517 and BLCA406](../benchmarks/performance_three_versions_2026-11-10/steps/README.md) | Wall time, memory, network comparisons and LUAD517 step timings. BLCA406 used matched scientific settings and source for CPU and both GPUs. |

The earliest CPU measurement used commit `4cd8eae`. Part of the LUAD517
run overlapped a second workload. The LUAD517 GPU comparison also changed
software and scratch storage. For a closer comparison of backends, use
BLCA406 and keep the desktop and laptop hardware distinct. Process-tree
PSS, maximum process RSS and device memory measure different resources.

## Earlier CPU optimizations

The [engine archive](../engine_performance/README.md) pairs each experiment's
protocol with its results and source revision. Each experiment measures a
specific change under its own conditions. Use the workflow runs to estimate
total savings.

| Stage | Experiments |
| --- | --- |
| Preparing scores | [Rank caching](../engine_performance/rank_cache/README.md) and [removing an unused bandwidth pass](../engine_performance/unused_bandwidth/README.md) |
| Adaptive partitioning | [Reusing workspaces](../engine_performance/ap_workspace/RESULTS_2026-08-08.md) and [stable quadrant scatter](../engine_performance/ap_quadrant_scatter/RESULTS_2026-08-08.md) |
| Graph storage | [Accession lookup](../engine_performance/adjacency_lookup/README.md) and [compact adjacency](../engine_performance/compact_adjacency/README.md) |
| DPI pruning | [Neighbor intersection](../engine_performance/dpi_intersection/README.md) and [skipping single-source work](../engine_performance/dpi_skip/README.md) |

The archive also contains a [sampling experiment](../engine_performance/without_replacement_sampling/README.md).
It evaluates how resampling affects the estimator and belongs with the
algorithm studies.
