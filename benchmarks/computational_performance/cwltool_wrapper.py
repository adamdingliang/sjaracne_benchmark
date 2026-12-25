#!/usr/bin/env python3
"""Resource limits and small-number formatting for cwltool 3.1.20240508115724."""
import sys

from cwltool.builder import Builder
from cwltool.executors import MultithreadedJobExecutor
from cwltool.main import main


def run():
    original = Builder.tostr

    def format_value(self, value):
        # Keep 1e-7 from being rounded to zero in the native command line.
        if isinstance(value, float) and 0 < value < 0.0001:
            return str(float(value))
        return original(self, value)

    Builder.tostr = format_value
    executor = MultithreadedJobExecutor()
    executor.max_cores = 4.0
    executor.max_ram = 16384
    args = []
    for name in ("PYTHONPATH", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS", "PYTHONNOUSERSITE"):
        args.extend(["--preserve-environment", name])
    return main(argsl=args + sys.argv[1:], executor=executor)


if __name__ == "__main__":
    sys.exit(run())
