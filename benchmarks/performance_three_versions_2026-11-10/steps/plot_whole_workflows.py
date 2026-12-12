"""Plot the saved LUAD517 and BLCA406 workflow and edge comparisons."""

import csv
from pathlib import Path

# Reuse the headless Matplotlib setup and PNG/PDF/SVG export.
from build_steps import plt, save_figure


HERE = Path(__file__).resolve().parent
COLORS = {"CPU": "#245875", "CUDA": "#b75424"}
KIB_PER_GIB = 1024**2


def load_runs(filename="whole_workflow_cpu_cuda.tsv"):
    with (HERE / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def run_label(run):
    return f"{run['backend']} · {run['configuration']}"


def clock_label(seconds):
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{int(hours)}:{int(minutes):02d}:{seconds:05.2f}".rstrip("0").rstrip(".")


def style_axis(axis, labels, title):
    axis.set_title(title, loc="left", fontweight="semibold", pad=12)
    axis.set_xticks(range(len(labels)), labels, fontsize=9)
    axis.spines[["top", "right"]].set_visible(False)
    axis.spines["left"].set_color("#bbc6cf")
    axis.spines["bottom"].set_color("#bbc6cf")
    axis.tick_params(axis="both", length=0, pad=7)
    axis.set_axisbelow(True)
    axis.grid(axis="y", color="#dce4e9")


def draw_bars(axis, runs, values, labels):
    colors = [COLORS[run["backend"]] for run in runs]
    bars = axis.bar(range(len(runs)), values, color=colors, width=0.63)
    axis.bar_label(bars, labels=labels, padding=4, fontsize=9, fontweight="semibold")


def save_plot(fig, folder, name):
    save_figure(fig, folder, name)
    # Normalize whitespace in the generated SVG without changing its layout.
    svg = folder / f"{name}.svg"
    lines = svg.read_text(encoding="utf-8").splitlines()
    svg.write_bytes(("\n".join(line.rstrip() for line in lines) + "\n").encode("utf-8"))


def plot_wall_time(runs, folder):
    fig, axes = plt.subplots(
        1, 2, figsize=(10.9, 4.8), gridspec_kw={"width_ratios": (4, 3)}
    )
    fig.subplots_adjust(left=0.085, right=0.98, top=0.80, bottom=0.21, wspace=0.30)
    fig.suptitle("End-to-end workflow wall time", x=0.038, ha="left", fontweight="bold")

    panels = (("LUAD517", 3600, "hours"), ("BLCA406", 60, "minutes"))
    for axis, (cohort, divisor, unit) in zip(axes, panels):
        cohort_runs = [run for run in runs if run["cohort"] == cohort]
        labels = [f"{run['backend']}\n{run['configuration']}" for run in cohort_runs]
        style_axis(axis, labels, cohort)
        seconds = [float(run["wall_seconds"]) for run in cohort_runs]
        values = [time / divisor for time in seconds]
        draw_bars(axis, cohort_runs, values, [clock_label(time) for time in seconds])
        axis.set_ylim(0, max(values) * 1.16)
        axis.set_ylabel(f"Wall time ({unit})")

    fig.text(0.038, 0.025, "* The original LUAD517 run partly overlapped MIBC372.", color="#4a555e")
    save_plot(fig, folder, "whole_cpu_cuda_wall_time")


def plot_host_memory(runs, folder):
    panels = (
        ("peak_process_rss_kib", KIB_PER_GIB, "Peak single-process RSS"),
        ("peak_tree_pss_gib", 1, "Peak sampled process-tree PSS"),
    )
    measurements = [[run for run in runs if run[field] != "NA"] for field, _, _ in panels]
    fig, axes = plt.subplots(2, 1, sharey=True, figsize=(10.9, 7.2))
    fig.subplots_adjust(left=0.085, right=0.98, top=0.87, bottom=0.18, hspace=0.70)
    fig.suptitle("Peak host memory", x=0.038, ha="left", fontweight="bold")
    fig.supylabel("Host memory (GiB)", x=0.035)

    for axis, (field, divisor, title), measured in zip(axes, panels, measurements):
        style_axis(axis, [f"{run['cohort']}\n{run_label(run)}" for run in measured], title)
        values = [float(run[field]) / divisor for run in measured]
        draw_bars(axis, measured, values, [f"{value:.3f}".rstrip("0").rstrip(".") for value in values])
        axis.set_ylim(0, 7)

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
    save_plot(fig, folder, "whole_cpu_cuda_peak_memory")


def plot_edge_differences(comparisons, folder):
    fig, axis = plt.subplots(figsize=(8.4, 4.4))
    fig.subplots_adjust(left=0.13, right=0.97, top=0.79, bottom=0.23)
    fig.suptitle("CPU–CUDA directed edge differences", x=0.04, ha="left", fontweight="bold")

    labels = [f"{row['cohort']}\n{int(row['shared_edges']):,} shared edges" for row in comparisons]
    style_axis(axis, labels, "")
    axis.set_ylabel("Edges unique to one backend")
    width = 0.28
    largest_count = 0
    for backend, offset in (("CPU", -width / 2), ("CUDA", width / 2)):
        counts = [int(row[f"{backend.lower()}_edges"]) - int(row["shared_edges"]) for row in comparisons]
        positions = [index + offset for index in range(len(comparisons))]
        bars = axis.bar(positions, counts, width=width, color=COLORS[backend], label=f"{backend}-only")
        axis.bar_label(bars, padding=5, fontweight="semibold")
        largest_count = max(largest_count, max(counts))

    axis.set_xlim(-0.5, len(comparisons) - 0.5)
    axis.set_yticks(range(largest_count + 1))
    axis.set_ylim(0, largest_count + 0.7)
    axis.legend(frameon=False, ncol=2, loc="upper right", bbox_to_anchor=(1, 1.17))
    save_plot(fig, folder, "cpu_cuda_edge_differences")


if __name__ == "__main__":
    records = load_runs()
    figures = HERE / "figures"
    plot_wall_time(records, figures)
    plot_host_memory(records, figures)
    plot_edge_differences(load_runs("cpu_cuda_edge_counts.tsv"), figures)
