"""Run one Linux command on CPUs 0–3 and report wall time and host memory."""
import json
import os
from pathlib import Path
import subprocess
import sys
from time import perf_counter

import psutil


def measure(command):
    for library in ("OMP", "OPENBLAS", "MKL", "NUMEXPR"):
        os.environ[library + "_NUM_THREADS"] = "1"
    os.environ.update(PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1")
    samples = []
    args = ["/usr/bin/time", "-v", "-o", "time.txt", "taskset", "-c", "0-3", *command]
    with Path("workflow.log").open("xb") as log:
        start = perf_counter()
        with subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT) as child:
            root = psutil.Process(child.pid)
            while child.poll() is None:
                pss = misses = 0
                try:
                    processes = [root] + root.children(recursive=True)
                except psutil.NoSuchProcess:
                    continue
                for process in processes:
                    try:
                        pss += process.memory_full_info().pss
                    except psutil.Error:
                        misses += 1
                samples.append((perf_counter() - start, pss, misses))
                try:
                    child.wait(timeout=0.25)
                except subprocess.TimeoutExpired:
                    pass
        wall = perf_counter() - start
    Path("samples.json").write_text(json.dumps(samples))
    if child.returncode:
        raise SystemExit(f"Workflow exited with status {child.returncode}. Check workflow.log.")
    _, peak, missing = max(samples, key=lambda row: row[1])
    print(json.dumps(dict(wall_seconds=wall, peak_tree_pss_bytes=peak,
                          missing_at_peak=missing, samples=len(samples))))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python measure.py COMMAND [ARGUMENTS ...]")
    measure(sys.argv[1:])
