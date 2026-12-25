# Historical CPU workflows

[Performance report](README.md) · [Methods and data](methods.md) · [CPU–CUDA comparison](cuda.md)

## Which version ran on LUAD517?

The four-worker LUAD517 benchmark used [`4cd8eae`](https://github.com/jyyulab/SJARACNe/commit/4cd8eae2d63eebad8f4329bd907c7fb8877ebc29). Its package reports `0.2.1`, but the upstream [`0.2.1` tag](https://github.com/jyyulab/SJARACNe/tree/0.2.1) points to `2922ec9`, whose package reports `0.2.0`. The [18 intervening commits](https://github.com/jyyulab/SJARACNe/compare/0.2.1...4cd8eae2d63eebad8f4329bd907c7fb8877ebc29) include workflow changes. The historical 25-hour result therefore belongs to `4cd8eae`. There is no corresponding tagged 0.2.1 time for LUAD517 or BLCA406 in this series.

## Four-worker history

Each cell gives full workflow elapsed time and sampled peak process-tree PSS. The CPU jobs used four logical CPUs of an Intel Core i7-10700F under WSL, the same input files per dataset and a shared storage location. LUAD517 included 29,841 genes and 1,929 requested hubs.

| Version and source | Sparse fixture | LUAD517 |
| --- | ---: | ---: |
| SJARACNe `4cd8eae` | 202.22 s · 0.321 GiB | 25h 09m 09s* · 6.178 GiB |
| [SJARACNe v0.3.0](https://github.com/jyyulab/SJARACNe/commit/12113fbc80d753d945598ffc2c7d9e45787bc8e0) | 37.56 s · 0.390 GiB | 2h 24m 38s · 4.089 GiB |
| [SJARACNe2 v0.4.0](https://github.com/adamdingliang/SJARACNe2/commit/8c0c1e08f99cbf14b58265a167459bf766593ef8) | 190.59 s · 0.536 GiB | 1h 31m 55s · 2.219 GiB |

`*` The LUAD517 `4cd8eae` workflow overlapped [MIBC372](../performance_three_versions_2026-11-10/concurrent_workloads.json) on separate logical CPUs. They still shared cache, memory bandwidth, power and storage.

On LUAD517 the v0.4.0 workflow finished sooner than v0.3.0. The order reversed on the sparse fixture. The older workflows drew full-size samples with replacement and applied DPI to every resample. SJARACNe2 used 80% subsamples without replacement and applied DPI once after consensus. Changes to MI calibration and workflow overhead also affect these times.

## Supporting measurements

- [Complete case records](../performance_three_versions_2026-11-10/overall.tsv) and [historical CPU report](../performance_three_versions_2026-11-10/README.md) include matched native controls and component replays.
- [LUAD517 step plots](../performance_three_versions_2026-11-10/steps/README.md#luad517-step-comparison) separate MI, DPI and final network construction. Some phases overlap, so adding step durations can overestimate elapsed time.
- [Engineering studies](../../docs/engineering.md) cover the algorithm and implementation changes.
