"""Reproduce the THP-1 screen-level F1 and conditional AUROC review."""

import argparse
import csv
import io
import math
from collections import defaultdict
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
SCREENS = ("cellpooledKD", "cellpooledKO", "conventionalKD", "conventionalKO")
BOUNDS = {"TF": (0.5, 1.5), "SIG": (1.0, 2.5)}
PREFERRED = {"TF": (0.7, 1.2), "SIG": (1.0, 2.0)}
WINDOWS = {"rank_010": 0.010, "rank_005": 0.005}
KEY = ("panel", "pb", "k", "dpi_offset")
FIELDS = KEY + (
    "screen", "eligible_sources", "eligible_edges", "recovered_positives",
    "reference_positives", "emitted_auroc", "median_targets", "baseline_median", "min_hits",
)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def render(rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def key(row):
    return row["panel"], float(row["pb"]), int(row["k"]), float(row["dpi_offset"])


def summarize(rows):
    groups = defaultdict(dict)
    constants = {}
    for row in rows:
        setting = key(row)
        screen = row["screen"]
        if screen not in SCREENS or screen in groups[setting] or setting[0] not in BOUNDS:
            raise ValueError(f"Unexpected or duplicate record for {setting} {screen}")
        fixed = tuple(row[f] for f in ("eligible_sources", "reference_positives",
                                       "baseline_median", "min_hits"))
        if constants.setdefault((setting[0], screen), fixed) != fixed:
            raise ValueError(f"Inconsistent reference for {setting} {screen}")
        groups[setting][screen] = row

    results = []
    for setting, records in sorted(groups.items()):
        if set(records) != set(SCREENS):
            raise ValueError(f"Incomplete screens for {setting}")
        low, high = BOUNDS[setting[0]]
        preferred_low, preferred_high = PREFERRED[setting[0]]
        f1, auc, coverage, ratios, medians = [], [], [], [], {}
        passes = True
        for screen in SCREENS:
            row = records[screen]
            hits = int(row["recovered_positives"])
            edges = int(row["eligible_edges"])
            positives = int(row["reference_positives"])
            score = float(row["emitted_auroc"])
            if not (0 < hits < edges and hits <= positives and 0 <= score <= 1):
                raise ValueError(f"Invalid counts or AUROC for {setting} {screen}")
            f1.append(2 * hits / (edges + positives))
            coverage.append(hits / positives)
            auc.append(score)
            passes &= hits >= int(row["min_hits"])
            median = float(row["median_targets"])
            medians[screen + "_median"] = median
            ratios.append(median / float(row["baseline_median"]))
        results.append({
            **dict(zip(KEY, setting)), "f1": mean(f1), "emitted_auroc": mean(auc),
            "positive_coverage": mean(coverage), "ratio": mean(ratios), **medians,
            "within_bounds_screens": sum(low <= r <= high for r in ratios),
            "pass_coverage": passes, "pass_size": low <= mean(ratios) <= high,
            "preferred_size": preferred_low <= mean(ratios) <= preferred_high,
        })
    return results


def dominates(a, b):
    return (a["f1"] >= b["f1"] and a["emitted_auroc"] >= b["emitted_auroc"]
            and (a["f1"] > b["f1"] or a["emitted_auroc"] > b["emitted_auroc"]))


def rank(results):
    for panel, count in (("TF", 80), ("SIG", 91)):
        rows = [r for r in results if r["panel"] == panel]
        if len(rows) != count:
            raise ValueError(f"Expected {count} settings for {panel}")
        covered = [r for r in rows if r["pass_coverage"]]
        best = max(r["emitted_auroc"] for r in covered)
        qualified = [r for r in covered if r["pass_size"]]
        for row in rows:
            row.update(dict.fromkeys(WINDOWS, ""))
            row["front"] = row in qualified and not any(dominates(r, row) for r in qualified)
            row["auroc_gap"] = best - row["emitted_auroc"]
        for label, width in WINDOWS.items():
            band = [r for r in qualified if r["auroc_gap"] <= width]
            band.sort(key=lambda r: (-r["f1"], -r["emitted_auroc"], key(r)))
            for i, row in enumerate(band, 1):
                row[label] = i
            print(panel, label, len(band), "eligible, first", key(band[0])[1:])


def verify_source(results, original):
    """Check the original filters and band membership, independent of the new order."""
    index = {key(row): row for row in original}
    if len(original) != len(index) or set(index) != set(map(key, results)):
        raise ValueError("Source settings disagree")
    for row in results:
        old = index[key(row)]
        for name in ("emitted_auroc", "positive_coverage", "ratio", "within_bounds_screens",
                     *(s + "_median" for s in SCREENS)):
            if not math.isclose(row[name], float(old[name]), rel_tol=1e-12):
                raise ValueError(f"Source mismatch for {key(row)} {name}")
        for name in ("pass_coverage", "pass_size", "preferred_size"):
            if str(row[name]) != old[name]:
                raise ValueError(f"Filter mismatch for {key(row)} {name}")
        for name in WINDOWS:
            if bool(row[name]) != bool(old[name]):
                raise ValueError(f"Band mismatch for {key(row)} {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Original per_screen.tsv and rankings.tsv folder")
    parser.add_argument("--check", action="store_true", help="Check saved tables without writing")
    args = parser.parse_args()
    inputs = HERE / "screens.tsv"
    outputs = HERE / "settings.tsv"
    rows = read(args.source / "per_screen.tsv" if args.source else inputs)
    screens = [{f: r[f] for f in FIELDS} for r in rows]
    for row in screens:
        row["screen"] = row["screen"].removeprefix("THP1_")
    screens.sort(key=lambda r: (key(r), r["screen"]))
    results = summarize(screens)
    rank(results)
    if args.source:
        verify_source(results, read(args.source / "rankings.tsv"))
    for path, data in ((inputs, screens), (outputs, results)):
        if args.check:
            if path.read_text(encoding="utf-8") != render(data):
                raise SystemExit(f"Reproduction failed for {path.name}")
        elif path == outputs or args.source:
            path.write_bytes(render(data).encode("utf-8"))


if __name__ == "__main__":
    main()
