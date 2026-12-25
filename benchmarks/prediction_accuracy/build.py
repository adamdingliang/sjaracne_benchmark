"""Validate the published aggregates and draw the two report figures."""
import argparse
import csv
import io
import math
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
METHODS = ("PR69", "evaluated")
PANELS = ("TF", "SIG")
METACELL = {"TF": ("0.005", "10", "0.05"), "SIG": ("0.01", "10", "0.075")}
GROUPS = ("N1", "N3", "N4", "A100", "A300", "A999")
COHORTS = ("BRCA100", "LUAD517", "BLCA406")


def read(name):
    with (HERE / "data" / (name + ".tsv")).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def subset(rows, **filters):
    return [r for r in rows if all(r[k] == v for k, v in filters.items())]


def check_scores(r, hits, predictions, positives):
    assert 0 <= hits <= min(predictions, positives)
    assert predictions <= int(r["edges"])
    for k, expected in (("precision", hits / predictions), ("recall", hits / positives),
                        ("f1", 2 * hits / (predictions + positives))):
        assert math.isclose(float(r[k]), expected, abs_tol=1e-10), (r, k)
    assert 0 <= float(r["conditional_auroc"]) <= 1


def profile(row):
    return row["p"], row["k"], row["dpi_offset"]


def validate(dream, bulk, meta):
    assert len(dream) == 90 and len(bulk) == 30 and len(meta) == 40
    rankings = read("dream_rankings")
    assert len(rankings) == 80
    selected, = subset(rankings, result="selected")
    assert (float(selected["pb"]), int(selected["k"]), float(selected["dpi_offset"])) == (.001, 15, .05)
    omissions = read("dream_held_out")
    assert sorted(r["held_out"] for r in omissions) == sorted(GROUPS)
    for group in GROUPS:
        group_rows = subset(dream, group=group)
        names = {r["dataset"] for r in group_rows}
        assert len(names) == (5 if group.startswith("A") else 1)
        fitted = subset(group_rows, block="main", method="evaluated")
        for col in ("conditional_auroc", "f1", "recall", "median_targets"):
            assert math.isclose(mean(float(r[col]) for r in fitted),
                                float(selected[group + "_" + col]), abs_tol=1e-10)
        for name in names:
            rows = subset(group_rows, dataset=name)
            check_blocks(rows)
            assert len({int(r["TP"]) + int(r["FN"]) for r in rows}) == 1
            for r in rows:
                tp = int(r["TP"])
                check_scores(r, tp, tp + int(r["FP"]), tp + int(r["FN"]))
    for cohort in COHORTS:
        for panel in PANELS:
            rows = subset(bulk, dataset=cohort, panel=panel)
            check_blocks(rows)
            for method in ("released", "evaluated"):
                overlap = {float(r["repeat_jaccard"]) for r in subset(rows, method=method)}
                assert len(overlap) == 1 and 0 <= overlap.pop() <= 1
    earlier = read("dec19")
    alternate = read("sig_alternative")
    assert len(earlier) == 20 and len(alternate) == 10
    for group, n in (("THP-1", 4), ("Donors", 6)):
        screens = {r["screen"] for r in subset(meta, group=group)}
        assert len(screens) == n
        for screen in screens:
            for panel in PANELS:
                pair = subset(meta, screen=screen, panel=panel)
                assert sorted(r["method"] for r in pair) == list(METHODS)
                for k in ("shared_edges", "shared_hits", "matched_hubs", "matched_targets"):
                    assert pair[0][k] == pair[1][k]
                baseline, = subset(pair, method="PR69")
                evaluated, = subset(pair, method="evaluated")
                assert profile(baseline) == ("1e-7", "NA", "NA")
                assert profile(evaluated) == METACELL[panel]
                original, = subset(earlier, screen=screen, panel=panel)
                rows = pair + [original]
                if panel == "SIG":
                    # Only the main table includes metrics paired against PR69.
                    assert all(evaluated[k] == v for k, v in original.items())
                    other, = subset(alternate, screen=screen, panel=panel)
                    assert profile(other) == ("0.005", "10", "0.05")
                    rows.append(other)
                for k in ("all_hubs", "eligible_hubs", "positive_labels"):
                    assert len({r[k] for r in rows}) == 1
                for r in rows:
                    check_scores(r, int(r["hits"]), int(r["eligible_edges"]),
                                 int(r["positive_labels"]))
                for r in pair:
                    assert int(r["shared_edges"]) <= int(r["eligible_edges"])
                    assert int(r["shared_hits"]) <= int(r["hits"])
                    assert math.isclose(float(r["matched_precision"]),
                                        float(r["matched_hits"]) / int(r["matched_targets"]))
                    assert math.isclose(float(r["inside"]) + float(r["below20"])
                                        + float(r["above1000"]), 1)


def check_blocks(rows):
    assert len(rows) == 5
    assert {(r["method"], r["block"]) for r in rows} == {
        ("PR69", "main"), ("released", "main"), ("released", "repeat"),
        ("evaluated", "main"), ("evaluated", "repeat")}
    assert len({r["requested_hubs"] for r in rows}) == 1
    assert all(int(r["active_hubs"]) <= int(r["requested_hubs"]) for r in rows)


def summarize(dream, bulk, meta):
    for study, panels in (("DREAM", ("All",)), ("THP-1", PANELS), ("Donors", PANELS),
                          *((c, PANELS) for c in COHORTS)):
        for panel in panels:
            for method in METHODS:
                if study == "DREAM":
                    runs = subset(dream, method=method, block="main")
                    groups = [subset(runs, group=g) for g in GROUPS]
                elif study in COHORTS:
                    groups = [subset(bulk, dataset=study, panel=panel,
                                     method=method, block="main")]
                else:
                    groups = [subset(meta, group=study, panel=panel, method=method)]
                row = dict(study=study, panel=panel, method=method)
                for col in ("f1", "conditional_auroc", "precision", "recall", "median_targets",
                            "adjusted_r2", "shared_auroc", "matched_precision"):
                    if col in groups[0][0]:
                        value = mean(mean(float(r[col]) for r in group) for group in groups)
                        row[col] = f"{value:.10f}"
                    else:
                        row[col] = "NA"
                yield row


def draw(summary, structure):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter

    navy, teal, ink, grey = "#285879", "#00796C", "#142D43", "#485F72"
    if structure:
        columns = [("median_targets", "Median targets per hub", (0, 700), 1),
                   ("adjusted_r2", "Adjusted scale-free R²", (0.2, 1), 3)]
        title = "Network size and degree distribution"
        foot = "LUAD517 and BLCA406 show individual cohorts. THP-1 and donor values are means across screens."
        name = "structure"
    else:
        columns = [("f1", "F1", (0, 0.15), 2),
                   ("conditional_auroc", "Conditional AUROC", (0.4, 0.8), 3)]
        title = "Edge recovery and ranking"
        foot = "Means give equal weight to six DREAM groups, four THP-1 screens or six screens from three donors."
        name = "accuracy"
    pairs = [(a, b) for a, b in zip(summary[::2], summary[1::2])
             if all(a[key] != "NA" for key, *_ in columns)]
    if structure:
        studies = ("LUAD517", "BLCA406", "THP-1", "Donors")
        pairs = [pair for study in studies for pair in pairs if pair[0]["study"] == study]
    n = len(pairs)
    height = 2.8 + n * .47
    fig = plt.figure(figsize=(13, height), facecolor="white")
    fig.text(.025, 1-.36/height, title, fontsize=19, color=ink, weight="bold")
    methods = (("SJARACNe", navy, "o"), ("SJARACNe2", teal, "D"))
    for x, symbol, (label, color, _) in zip((.027, .19), ("●", "◆"), methods):
        fig.text(x, 1-.75/height, f"{symbol}  {label}", color=color, fontsize=12, weight="bold")
    profiles = "       ".join(f"{panel}   {' / '.join(values)}" for panel, values in METACELL.items())
    fig.text(.028, 1-1.07/height, "Metacell settings (MI p / K / DPI offset)       " + profiles,
             color=grey, fontsize=11)
    bottom = .82/height
    value_columns = (1.27, 1.72)
    for i, (key, label, bounds, digits) in enumerate(columns):
        left = .165 + .421*i
        ax = fig.add_axes([left, bottom, .209, n*.47/height])
        ax.set(xlim=bounds, ylim=(n-.5, -.5), yticks=[])
        ax.spines[:].set_visible(False)
        ax.tick_params(axis="x", length=0, labelsize=10, colors=grey, pad=6)
        ax.set_xticks(([0, 200, 400, 600, 700] if i == 0 else [.2, .4, .6, .8, 1])
                      if structure else ([0, .05, .10, .15] if i == 0 else [.4, .5, .6, .7, .8]))
        if key == "f1":
            ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
        if key == "conditional_auroc":
            ax.axvline(.5, color="#92A8BA", lw=1.3, ls="--")
        ax.grid(axis="x", color="#DBE5EC", lw=.8)
        ax.set_title(label, loc="left", fontsize=13, color=ink, weight="bold", pad=11)
        for x, (tag, color, _) in zip(value_columns, methods):
            ax.annotate(tag, xy=(x, 1), xycoords="axes fraction", xytext=(0, 11),
                        textcoords="offset points", ha="center", color=color, weight="bold", fontsize=11)
        for j, (a, b) in enumerate(pairs):
            if not i:
                tag = a["study"] + ("" if a["panel"] == "All" else "  ·  " + a["panel"])
                ax.text(-.67, j, tag, transform=ax.get_yaxis_transform(), color=ink, fontsize=11.3,
                        va="center", weight="bold")
            if j % 2 == 0:
                ax.axhspan(j-.5, j+.5, color="#F3F7F9", zorder=-1)
            vals = [float(r[key]) for r in (a, b)]
            assert all(bounds[0] <= v <= bounds[1] for v in vals), (key, vals)
            # Separate markers vertically when scores would overlap.
            offset = .155 if abs(vals[1] - vals[0]) < .045 * (bounds[1] - bounds[0]) else 0
            ys = (j - offset, j + offset)
            ax.plot(vals, ys, color="#9FB3BD", lw=3, zorder=2)
            for v, y, x, (_, color, marker) in zip(vals, ys, value_columns, methods):
                value = f"{v:.2%}" if key == "f1" else f"{v:.{digits}f}"
                ax.plot(v, y, marker, color=color, markersize=10 if marker == "o" else 8,
                        mec="white", mew=1, zorder=3)
                ax.text(x, j, value, transform=ax.get_yaxis_transform(), ha="center",
                        va="center", fontsize=11, weight="bold", color=color)
    fig.text(.025, .14/height, foot, color=grey, fontsize=10.5)
    (HERE / "figures").mkdir(exist_ok=True)
    fig.savefig(HERE / "figures" / (name + ".png"), dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check source values and summaries only.")
    args = parser.parse_args()
    data = [read(name) for name in ("dream", "bulk", "metacell")]
    validate(*data)
    summary = list(summarize(*data))
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=summary[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(summary)
    path = HERE / "data" / "summary.tsv"
    if args.check:
        assert path.read_text(encoding="utf-8") == stream.getvalue(), "Stale summary.tsv"
    else:
        path.write_bytes(stream.getvalue().encode())
        for structure in (False, True):
            draw(summary, structure)
    print("Checked 18 DREAM networks, 3 bulk cohorts and 10 Perturb-seq screens.")


if __name__ == "__main__":
    main()
