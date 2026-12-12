"""Plot the saved LUAD517 and BLCA406 whole-workflow measurements."""

import csv
from pathlib import Path

# Reuse the headless Matplotlib setup and PNG/PDF/SVG export.
from build_steps import plt, save_figure
from matplotlib.ticker import NullLocator


HERE = Path(__file__).resolve().parent
COLORS = {"CPU": "#245875", "CUDA": "#b75424"}
MARKERS = {"CPU": "s", "CUDA": "o"}
KIB_PER_GIB = 1024**2


def load_runs():
    with (HERE / "whole_workflow_cpu_cuda.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def run_label(run):
    return f"{run['backend']} · {run['configuration']}"


def clock_label(seconds):
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{int(hours)}:{int(minutes):02d}:{seconds:05.2f}".rstrip("0").rstrip(".")


def style_axis(axis, labels, title):
    axis.set_title(title, loc="left", fontweight="semibold", pad=12)
    axis.set_yticks(range(len(labels)), labels)
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.spines["bottom"].set_color("#bbc6cf")
    axis.tick_params(axis="both", length=0, pad=7)
    axis.set_axisbelow(True)
    axis.grid(axis="x", color="#dce4e9")


def plot_wall_time(runs, folder):
    fig, axes = plt.subplots(
        2, 1, sharex=True, figsize=(9.8, 5.7), gridspec_kw={"height_ratios": (4, 3)}
    )
    fig.subplots_adjust(left=0.29, right=0.95, top=0.84, bottom=0.16, hspace=0.50)
    fig.suptitle("End-to-end workflow wall time", x=0.038, ha="left", fontweight="bold")

    for cohort, axis in zip(("LUAD517", "BLCA406"), axes):
        cohort_runs = [run for run in runs if run["cohort"] == cohort]
        style_axis(axis, [run_label(run) for run in cohort_runs], cohort)
        axis.set_xscale("log")
        axis.set_xlim(6, 3000)
        axis.set_ylim(len(cohort_runs) - 0.5, -0.5)
        for index, run in enumerate(cohort_runs):
            seconds = float(run["wall_seconds"])
            minutes = seconds / 60
            color = COLORS[run["backend"]]
            axis.scatter(minutes, index, color=color, marker=MARKERS[run["backend"]], s=52)
            axis.annotate(
                clock_label(seconds), (minutes, index), xytext=(8, 0),
                textcoords="offset points", va="center", color=color, fontweight="semibold",
            )

    axes[-1].set_xticks(
        [10, 30, 60, 180, 600, 1800], ["10 min", "30 min", "1 h", "3 h", "10 h", "30 h"]
    )
    axes[-1].xaxis.set_minor_locator(NullLocator())
    axes[-1].set_xlabel("Logarithmic time scale", labelpad=9)
    fig.text(0.038, 0.025, "* The original LUAD517 run partly overlapped MIBC372.", color="#4a555e")
    save_figure(fig, folder, "whole_cpu_cuda_wall_time")


def plot_host_memory(runs, folder):
    panels = (
        ("peak_process_rss_kib", KIB_PER_GIB, "Peak single-process RSS"),
        ("peak_tree_pss_gib", 1, "Peak sampled process-tree PSS"),
    )
    measurements = [[run for run in runs if run[field] != "NA"] for field, _, _ in panels]
    fig, axes = plt.subplots(
        2, 1, sharex=True, figsize=(9.8, 7.6),
        gridspec_kw={"height_ratios": [len(rows) for rows in measurements]},
    )
    fig.subplots_adjust(left=0.40, right=0.95, top=0.87, bottom=0.16, hspace=0.40)
    fig.suptitle("Peak host memory", x=0.038, ha="left", fontweight="bold")

    for axis, (field, divisor, title), measured in zip(axes, panels, measurements):
        style_axis(axis, [f"{run['cohort']} · {run_label(run)}" for run in measured], title)
        values = [float(run[field]) / divisor for run in measured]
        for index, (run, value) in enumerate(zip(measured, values)):
            color = COLORS[run["backend"]]
            axis.barh(index, value, color=color, height=0.60)
            axis.annotate(
                f"{value:.3f}".rstrip("0").rstrip("."), (value, index), xytext=(6, 0),
                textcoords="offset points", va="center", color=color, fontweight="semibold",
            )
        axis.set_ylim(len(measured) - 0.5, -0.5)

    axes[-1].set_xlim(0, 7)
    axes[-1].set_xlabel("Host memory (GiB)", labelpad=9)
    device_peaks = [
        f"{run_label(run)}: {run['peak_device_vram_mib']} MiB"
        for run in runs
        if run["peak_device_vram_mib"] != "NA"
    ]
    fig.text(0.038, 0.050, "* The original LUAD517 run partly overlapped MIBC372.", color="#4a555e")
    fig.text(
        0.038, 0.025,
        "Peak sampled device VRAM · " + " · ".join(device_peaks),
        color="#4a555e",
    )
    save_figure(fig, folder, "whole_cpu_cuda_peak_memory")


if __name__ == "__main__":
    records = load_runs()
    figures = HERE / "figures"
    plot_wall_time(records, figures)
    plot_host_memory(records, figures)
    # Normalize whitespace in the generated SVG without changing its layout.
    for filename in ("whole_cpu_cuda_wall_time.svg", "whole_cpu_cuda_peak_memory.svg"):
        svg = figures / filename
        lines = svg.read_text(encoding="utf-8").splitlines()
        svg.write_bytes(("\n".join(line.rstrip() for line in lines) + "\n").encode("utf-8"))
