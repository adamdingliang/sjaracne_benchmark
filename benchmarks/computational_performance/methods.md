# How to reproduce the performance comparison

[Performance report](README.md) · [CPU history](cpu.md) · [TCGA validation](cuda.md) · [Repository guide](../../docs/reproducibility.md)

## Tagged releases on the sparse fixture

The [upstream `0.2.1` tag](https://github.com/jyyulab/SJARACNe/tree/0.2.1) resolves to `2922ec9`. [SJARACNe2 v0.5.0](https://github.com/adamdingliang/SJARACNe2/commit/6b65bb136424b4b2434d17727d50871539165f7d) resolves to `6b65bb1`. The [fixture files](https://github.com/adamdingliang/SJARACNe2/tree/v0.5.0/tests/inputs) contain 500 observations, 1,170 genes and 127 requested TFs. Use LF line endings.

| File | SHA-256 |
| --- | --- |
| `Tcell1170.exp` | `f79afe124bc7d2f1521bd1f8647415faea6e10374d84612c0a0e7f48edc7506b` |
| `TcellTF.txt` | `1b770d0e8903010d20a9f2be14278f0ac3f248b2e5f09de51108c19245a838da` |

All 127 TF identifiers occur in the same 1,170-gene expression matrix. Each run used that matrix as its target universe. The workflows ran sequentially on an Intel Core i7-10700F desktop under WSL2, with native Linux scratch, logical CPUs 0–3, a 16 GiB workflow memory budget and one thread per numerical library. Each completed workflow used 100 TF resamples. Timing excludes setup, compilation and input staging.

- **SJARACNe** used `cwltool 3.1.20240508115724`, a four-core executor, bootstrap p = 10⁻⁷ and consensus p = 10⁻⁵. The [CWL wrapper](cwltool_wrapper.py) preserves small floating-point arguments because this runner rounded the bootstrap threshold to zero. The corrected native command received `-p 1e-07`. The wrapper leaves the tagged source unchanged.
- **SJARACNe2** used Sprocket 0.32.0, bootstrap p = 0.001, K = 15, DPI offset 0.05 and network QC. K and the offset override the v0.5.0 defaults. CPU used four workers. CUDA used one worker with ten seeds per task and one RTX 3060.

### Run commands

Use Linux with GNU time and `taskset`. Build both versions and the CUDA executable first. Set `REPORT` to this directory, `OLD` and `NEW` to the respective source trees, `LEGACY_ENV` to the Python environment with `psutil` and the pinned `cwltool`, and `SPROCKET` to the Sprocket executable. Use absolute paths and a fresh Linux working directory.

```bash
set -e
export TMPDIR="$PWD/tmp"
mkdir "$TMPDIR" shim legacy cpu cuda
install -m 755 "$REPORT/cwltool_wrapper.py" shim/cwltool
inputs="$NEW/tests/inputs"
common=(local -e "$inputs/Tcell1170.exp" -g "$inputs/TcellTF.txt" -n 100)
shim="$PWD/shim"
(
    cd legacy
    export PATH="$shim:$OLD/SJARACNe/bin:$LEGACY_ENV/bin:$PATH" PYTHONPATH="$OLD"
    "$LEGACY_ENV/bin/python" "$REPORT/measure.py" "$LEGACY_ENV/bin/python" \
        -m SJARACNe.sjaracne "${common[@]}" -o "$PWD/output" -pc 1e-5
)
export PATH="$NEW/.venv/bin:$PATH"
for backend in cpu cuda; do
    (
        cd "$backend"
        jobs=(--jobs 4)
        if [ "$backend" = cuda ]; then jobs=(--jobs 1 --cuda-seeds-per-task 10); fi
        "$LEGACY_ENV/bin/python" "$REPORT/measure.py" sjaracne "${common[@]}" -o "$PWD/output" \
            -tmp "$PWD/scratch" --network-type TF -pb 0.001 -k 15 --dpi-offset 0.05 \
            --engine sprocket --sprocket "$SPROCKET" --memory "16 GiB" \
            --mi-backend "$backend" "${jobs[@]}"
    )
done
```

[The measurement script](measure.py) times from process launch through exit using a monotonic clock and records GNU time statistics separately. About every 0.25 seconds it sums proportional set size (PSS) over the process tree, including the timing wrapper. PSS apportions shared pages. The maximum sampled sum can miss short peaks. Check the exit status, final outputs and effective native thresholds before comparing runs.

### Cross-checks

| Sparse fixture | Monotonic time (s) | GNU time (s) | PSS samples | Peak PSS (bytes) | Unique directed edges |
| --- | ---: | ---: | ---: | ---: | ---: |
| SJARACNe 0.2.1 | 199.61 | 209.09 | 780 | 390,845,440 | 69 |
| SJARACNe2 v0.5.0 CPU | 13.44 | 13.41 | 53 | 394,767,360 | 16 |
| SJARACNe2 v0.5.0 CUDA | 8.92 | 8.91 | 36 | 395,862,016 | 16 |

The fixture figures use the same monotonic clock for all three jobs. The 9.48-second discrepancy on the legacy run remains unexplained. Three process reads were missed during the legacy run, all outside its peak sample. All three peak samples covered the full observed process tree.

All 100 legacy MI calculations logged the intended p-value. Comparing unique ordered source–target pairs in the annotated networks showed that both v0.5.0 runs selected exactly the same 16 pairs. All 16 appeared in the 0.2.1 network. The fixture has no established ground truth for judging which network is more accurate.

## TCGA measurements

Both cohorts used 100 resamples of 80% without replacement, PCHIP at p = 0.001, depth 40, K = 20, consensus before dynamic DPI and offset 0.025. All [release validation workflows](cuda.md) used WSL2, Sprocket 0.32.0, in-memory consensus and built-in QC. Desktop GNU time reports elapsed seconds and peak resident set size (RSS) of the largest individual process. It cannot establish peak RAM for the entire workflow. Laptop memory samples used one-second intervals. Historical CPU tree PSS used half-second intervals.

The [workflow table](workflows.tsv) combines the [historical records](../performance_three_versions_2026-11-10/steps/whole_workflow_cpu_cuda.tsv), the LUAD517 12-worker CPU release log and the sparse fixture measurements. `NA` indicates an unavailable or inapplicable measurement or no recorded concurrent workload. The [validation table](validation.tsv) records input and output hashes from completed manifests. Directed edges are ordered source–target pairs. Jaccard overlap divides the number of shared pairs by the union size. MI differences use stored scores on shared edges.

Run `python plot.py` in this directory with Python 3.10+ and Matplotlib 3.7+ to regenerate the three PNGs from the two TSV files.
