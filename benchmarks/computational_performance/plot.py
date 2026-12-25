"""Check the LUAD517 tables and render the primary report figures."""
import csv
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from compare_luad import COMMITS

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
INK, MUTED, GRID = "#162E43", "#486275", "#DDE7EC"
COLORS = ("#294E71", "#47749B", "#388B91", "#007467", "#5B54A1")
LABELS = ("0.2.1 · 4cd8eae", "v0.3.0", "v0.4.0", "v0.5.0 CPU", "v0.5.0 CUDA")


def records(filename):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        return [r for r in csv.DictReader(stream, delimiter="\t")
                if r.get("cohort", "LUAD517") == "LUAD517"]


def read_data():
    runs = records("workflows.tsv")
    if tuple(r["commit"] for r in runs) != COMMITS:
        raise ValueError("Expected five LUAD517 workflows in historical order")
    sizes, differences = {}, {}
    for row in records("luad_edges.tsv"):
        pair = (row["left"], row["right"])
        if pair in differences:
            raise ValueError(f"Repeated comparison {pair}")
        shared = int(row["shared_edges"])
        for side in ("left", "right"):
            identity = (int(row[side + "_edges"]), row[side + "_sha256"])
            if identity != sizes.setdefault(row[side], identity):
                raise ValueError(f"Inconsistent network identity for {row[side]}")
            if identity[0] != shared + int(row[side + "_only"]):
                raise ValueError(f"Inconsistent edge counts for {pair}")
        delta = int(row["left_only"]) + int(row["right_only"])
        if delta != int(row["difference"]) or abs(
                100 * shared / (shared + delta) - float(row["jaccard_pct"])) > 1e-8:
            raise ValueError(f"Inconsistent overlap for {pair}")
        differences[pair] = delta
    if set(differences) != set(combinations(COMMITS, 2)):
        raise ValueError("Expected ten distinct pairs")
    validation, = records("validation.tsv")
    for backend, commit in zip(("cpu", "cuda"), COMMITS[-2:]):
        if sizes[commit] != (int(validation[backend + "_edges"]),
                             validation[backend + "_network_sha256"]):
            raise ValueError(f"{backend} differs from the release validation record")
    if sum(sizes[c][0] for c in COMMITS[-2:]) - 2 * int(validation["shared_edges"]) != differences[COMMITS[-2:]]:
        raise ValueError("CPU and CUDA edge overlap differs from the release validation record")
    return runs, sizes, differences


def duration(total):
    hours, remainder = divmod(round(total), 3600)
    minutes, seconds = divmod(remainder, 60)
    return (f"{hours}h " if hours else "") + f"{minutes:02}m {seconds:02}s"


def save(fig, filename):
    fig.savefig(OUT / filename, dpi=165, facecolor="white")
    plt.close(fig)


def resources(runs, memory=False):
    fig = plt.figure(figsize=(11.6, 4.65))
    ax = fig.add_axes([.074, .245, .905, .555])
    if memory:
        title = "Peak host memory per process"
        unit = "GiB"
        subtitle = "Maximum RSS of the largest individual process. GPU memory and summed worker memory are excluded."
        values = [int(r["peak_process_rss_kib"]) / 1024**2 for r in runs]
        labels = [f"{v:.3f} GiB" for v in values]
        top, ticks = 7.6, range(0, 8)
    else:
        title = "End-to-end wall time"
        unit = "Hours"
        subtitle = "100 resamples per workflow. The first and fourth runs each overlapped another job."
        seconds = [float(r["wall_seconds"]) for r in runs]
        values = [s / 3600 for s in seconds]
        labels = [duration(s) for s in seconds]
        top, ticks = 29, range(0, 26, 5)
    fig.text(.027, .912, "LUAD517   /   " + title, color=INK, weight="bold", fontsize=18)
    fig.text(.028, .843, subtitle, color=MUTED, fontsize=11)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.spines[:].set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color("#ACC0CA")
    ax.set(xlim=(-.5, 4.5), ylim=(0, top), xticks=[], yticks=list(ticks))
    ax.set_ylabel(unit, color=MUTED, fontsize=11, labelpad=9)
    ax.tick_params(axis="y", length=0, colors=MUTED, pad=8, labelsize=10)
    bars = ax.bar(range(len(runs)), values, width=.56, color=COLORS)
    ax.bar_label(bars, labels=labels, padding=5, fontsize=12, weight="bold", color=INK)
    for i, r in enumerate(runs):
        t = ax.get_xaxis_transform()
        workers = (f'{r["resample_workers"]} CPU workers' if r["backend"] == "CPU"
                   else r["backend"])
        for y, text, color, weight in [
                (-.055, "SJARACNe" if i < 2 else "SJARACNe2", MUTED, "normal"),
                (-.143, LABELS[i], COLORS[i], "bold"),
                (-.23, workers, INK, "normal")]:
            ax.text(i, y, text, transform=t, ha="center", va="top",
                    color=color, fontsize=11, weight=weight)
    fig.text(.028, .035, "The 0.2.1 label is the package version of the measured build. "
             "Both v0.5.0 runs used release-validation builds.", fontsize=10, color=MUTED)
    save(fig, "peak_memory.png" if memory else "wall_time.png")


def edge_matrix(sizes, differences):
    fig = plt.figure(figsize=(11.6, 5.35))
    fig.text(.027, .923, "LUAD517   /   Directed edge differences", color=INK, weight="bold", fontsize=18)
    fig.text(.028, .858, "Each cell counts edges present in just one of the two networks. "
             "Zero means identical directed edge sets.", color=MUTED, fontsize=11)
    ax = fig.add_axes([.233, .105, .747, .635])
    ax.set(xlim=(0, 5), ylim=(5, 0))
    ax.axis("off")
    for i, commit in enumerate(COMMITS):
        ax.text(i+.5, -.22, LABELS[i], ha="center", va="center", fontsize=11,
                color=COLORS[i], weight="bold")
        ax.text(-.12, i+.34, LABELS[i], ha="right", va="center", fontsize=11.5,
                color=COLORS[i], weight="bold")
        ax.text(-.12, i+.67, f"{sizes[commit][0]:,} edges", ha="right", va="center",
                fontsize=10.5, color=MUTED)
        for j, other in enumerate(COMMITS):
            if i == j:
                bg, fg, value = "#F6F8FA", "#8196A3", "—"
            else:
                count = differences[(commit, other) if i < j else (other, commit)]
                bg, fg = (("#294E71", "white") if count > 1000 else
                          ("#BDE6DE", "#005B50") if count else ("#E2ECF2", INK))
                value = f"{count:,}"
            ax.add_patch(Rectangle((j, i), 1, 1, fc=bg, ec="white", lw=3))
            ax.text(j+.5, i+.5, value, fontsize=13, color=fg, ha="center",
                    va="center", weight="bold")
    fig.text(.028, .038, "SJARACNe 0.2.1 and v0.3.0 used the legacy workflow. "
             "SJARACNe2 v0.4.0 and v0.5.0 used consensus before DPI.", fontsize=10, color=MUTED)
    save(fig, "edge_differences.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    runs, sizes, differences = read_data()
    resources(runs)
    resources(runs, memory=True)
    edge_matrix(sizes, differences)
