# TCGA workflow timings and CPU–CUDA agreement

[Performance report](README.md) · [Methods and data](methods.md) · [CPU history](cpu.md)

## Full TF workflows

Each row covers 100 resamples, consensus, DPI, annotation and built-in network QC. CPU runs used 12 resample workers. CUDA runs used one worker on one GPU. The desktop runs used GNU time, which reports peak RSS for the largest individual process. The laptop sampled process-tree PSS and device-wide VRAM once per second.

| Cohort | Backend | Source | Wall time | Peak host memory | Peak VRAM |
| --- | --- | --- | ---: | ---: | ---: |
| LUAD517 | CPU | [`5ae8c07`][release] | 40m 39.77s* | 6.412 GiB RSS | — |
| LUAD517 | RTX 3060 | [`ea0c297`][batched] | 18m 44.97s | 1.481 GiB RSS | Unmeasured |
| BLCA406 | CPU | [`5ae8c07`][release] | 29m 57.94s | 5.355 GiB RSS | — |
| BLCA406 | RTX 3060 | [`5ae8c07`][release] | 18m 07.57s* | 1.344 GiB RSS | Unmeasured |
| BLCA406 | RTX 5070 Laptop | [`5ae8c07`][release] | 8m 15.70s | 1.58 GiB PSS | 190 MiB |

`*` The LUAD517 CPU and BLCA406 RTX 3060 runs overlapped on the desktop. The laptop used a different host and a 15 GiB Sprocket memory limit. These conditions prevent a controlled estimate of GPU speedup.

The [v0.5.0 release](https://github.com/adamdingliang/SJARACNe2/releases/tag/v0.5.0) includes the validated `5ae8c07` code. The earlier LUAD517 CUDA workflow tested [batched CPU annotation](https://github.com/adamdingliang/SJARACNe2/issues/36). Within each cohort the input hashes and scientific settings matched.

## Directed edges after consensus and DPI

| Cohort | CPU | CUDA | Shared | CPU only | CUDA only | Jaccard | Largest absolute MI difference on shared edges |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LUAD517 | 272,586 | 272,588 | 272,584 | 2 | 4 | 99.9978% | 0.0007574 |
| BLCA406 | 267,566 | 267,566 | 267,563 | 3 | 3 | 99.9978% | 0.0007076 |

The two BLCA406 GPU hosts produced byte-identical three-column and annotated networks. CPU and CUDA shared almost all edges, but some MI scores differed. The [validation table](validation.tsv) records input and three-column network SHA-256 hashes, counts and full-precision maxima.

As an additional regression check, SJARACNe2 CPU reproduced the v0.4.0 directed edges and MI values in both cohorts. The BLCA406 v0.4.0 comparison used a replay, so it supplies no full-workflow timing.

[release]: https://github.com/adamdingliang/SJARACNe2/commit/5ae8c0751c096e8c579d27a26ff97626c2738284
[batched]: https://github.com/adamdingliang/SJARACNe2/commit/ea0c29744c456ec6f050023d09a8d480590ca81c
