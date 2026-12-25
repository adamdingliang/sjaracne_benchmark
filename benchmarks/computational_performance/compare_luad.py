"""Reproduce the ten pairwise LUAD517 comparisons from saved network files."""
import argparse
import csv
import hashlib
import io
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMITS = ("4cd8eae", "12113fb", "8c0c1e0", "5ae8c07", "ea0c297")


def read_network(path):
    """Use ordered IDs. The annotation columns and MI precision vary by version."""
    digest = hashlib.sha256()
    pairs = set()
    with path.open("rb") as stream:
        header = next(stream)
        digest.update(header)
        if header.split(b"\t")[:2] != [b"source", b"target"]:
            raise ValueError(f"{path.name} needs source and target as its first two columns")
        for n, line in enumerate(stream, 2):
            digest.update(line)
            source, target, _ = line.split(b"\t", 2)
            if not source or not target or source == target or (source, target) in pairs:
                raise ValueError(f"Missing, self or duplicate edge in {path.name} at line {n}")
            pairs.add((source, target))
    return digest.hexdigest(), pairs


def compare(paths):
    networks = {}
    hashes = {}
    for commit, path in zip(COMMITS, paths, strict=True):
        digest, pairs = read_network(path)
        hashes[commit] = digest
        networks.setdefault(digest, pairs)
    for left, right in combinations(COMMITS, 2):
        a, b = networks[hashes[left]], networks[hashes[right]]
        shared = len(a & b)
        left_only, right_only = len(a) - shared, len(b) - shared
        yield dict(left=left, right=right, left_edges=len(a), right_edges=len(b),
                   shared_edges=shared, left_only=left_only, right_only=right_only,
                   difference=left_only + right_only,
                   jaccard_pct=f"{100 * shared / (len(a) + len(b) - shared):.8f}",
                   left_sha256=hashes[left], right_sha256=hashes[right])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("networks", nargs=len(COMMITS), type=Path, metavar="FILE",
                        help="Input files, ordered by commit " + ", ".join(COMMITS))
    parser.add_argument("--write", action="store_true", help="Replace the comparison table")
    args = parser.parse_args()
    rows = list(compare(args.networks))
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    table = HERE / "luad_edges.tsv"
    if args.write:
        table.write_bytes(stream.getvalue().encode())
    elif table.read_text(encoding="utf-8") != stream.getvalue():
        raise SystemExit("Network hashes or comparison results differ from luad_edges.tsv")
    print(f"Compared {len(COMMITS)} networks across {len(rows)} pairs.")


if __name__ == "__main__":
    main()
