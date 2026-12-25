"""Render the report figures with Python 3.10+ and Matplotlib."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
INK, MUTED, GRID = "#162e43", "#42586b", "#dce5ec"
LEGACY, CPU, CUDA = "#285879", "#008678", "#5b54a1"


def records(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def chart(ax, title, labels, values, colors, strings, limit=None):
    ax.set_title(title, loc="left", color=INK, fontsize=13, weight="bold", pad=12)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_ylim(0, limit or 1.24 * max(values))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5, integer=True))
    ax.tick_params(length=0, pad=7, colors=MUTED, labelsize=10)
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    bars = ax.bar(range(len(labels)), values, color=colors, width=0.6)
    ax.set_xticks(range(len(labels)), labels)
    ax.bar_label(bars, labels=strings, padding=5, fontsize=11, weight="bold", color=INK)
    ax.margins(x=0.09)


def save(fig, name):
    fig.savefig(OUT / name, dpi=175, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)


def workflow_panels(rows, memory):
    # The historical LUAD run is a separate comparison in the CPU appendix.
    groups = []
    for cohort in ("Tcell_sparse", "LUAD517", "BLCA406"):
        subset = [r for r in rows if r["cohort"] == cohort and r["commit"] != "4cd8eae"]
        if not subset:
            continue
        fixture = cohort == "Tcell_sparse"
        if memory:
            key = "peak_tree_pss_gib" if fixture else "peak_process_rss_kib"
            scale = 1 / 1024 if fixture else 1024**2
            units = "tree PSS, MiB" if fixture else "process RSS, GiB"
        else:
            key = "wall_seconds"
            scale = 1 if fixture else 60
            units = "seconds" if fixture else "minutes"
        subset = [r for r in subset if r[key] != "NA"]
        values = [float(r[key]) / scale for r in subset]
        labels, colors = [], []
        for row in subset:
            if row["commit"] == "2922ec9":
                label, color = "0.2.1\nCPU", LEGACY
            elif row["backend"] == "CPU":
                label, color = ("v0.5.0\nCPU" if fixture else "CPU\n12 workers"), CPU
            else:
                label = "v0.5.0\nCUDA" if fixture else row["backend"].replace(" Laptop", "\nLaptop")
                color = CUDA
            labels.append(label + ("*" if row["other_workload"] != "NA" else ""))
            colors.append(color)
        groups.append((("Sparse fixture" if fixture else cohort) + " · " + units, labels, values, colors))
    fig, axes = plt.subplots(1, len(groups), figsize=(4.2 * len(groups), 3.3), layout="constrained")
    # Use a common y scale within the two TCGA cohorts for each resource.
    limit = 1.25 * max(max(g[2]) for g in groups if not g[0].startswith("Sparse"))
    for ax, (title, labels, values, colors) in zip(axes, groups):
        digits = 2 if (memory and "GiB" in title) else 1
        strings = [f"{v:.{digits}f}" for v in values]
        chart(ax, title, labels, values, colors, strings, None if title.startswith("Sparse") else limit)
    save(fig, "peak_memory.png" if memory else "wall_time.png")


def parity_panels(rows):
    fig, axes = plt.subplots(1, len(rows), figsize=(8.8, 2.75), layout="constrained")
    for ax, row in zip(axes, rows):
        shared = int(row["shared_edges"])
        counts = [int(row[f"{backend}_edges"]) - shared for backend in ("cpu", "cuda")]
        title = f"{row['cohort']}  ·  {shared:,} shared edges"
        chart(ax, title, ["CPU only", "CUDA only"], counts, [CPU, CUDA], counts, 5)
    save(fig, "edge_differences.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    workflows = records("workflows.tsv")
    for show_memory in (False, True):
        workflow_panels(workflows, show_memory)
    parity_panels(records("validation.tsv"))
