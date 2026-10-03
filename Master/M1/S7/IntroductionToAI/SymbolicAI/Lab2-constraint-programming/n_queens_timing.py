#!/usr/bin/env python3
"""Question 5: time the binary and the global N-queens models side by side.

For each board size, both models are built and solved once for a first
solution; the table reports the constraint count, the time to build the
model in Python and the solver's own wall time. The solver runs on a single
worker so that the two models are compared without parallel-search noise,
and each solve is capped at TIME_LIMIT_SECONDS.

Usage: python n_queens_timing.py [N ...]
"""

import sys
import time

from ortools.sat.python import cp_model

from n_queens import MODELS

DEFAULT_SIZES = [8, 16, 32, 64, 128, 256]
WORKERS = 1
TIME_LIMIT_SECONDS = 60.0  # a solve that has not finished by then is reported UNKNOWN


def time_model(model_name, n):
    """Build and solve one model; return (constraints, build_s, solve_s, status)."""
    start = time.perf_counter()
    model, _ = MODELS[model_name](n)
    build_seconds = time.perf_counter() - start
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = WORKERS
    solver.parameters.max_time_in_seconds = TIME_LIMIT_SECONDS
    status = solver.solve(model)
    constraint_count = len(model.proto.constraints)
    return constraint_count, build_seconds, solver.wall_time, solver.status_name(status)


if __name__ == "__main__":
    sizes = [int(argument) for argument in sys.argv[1:]] or DEFAULT_SIZES
    print(f"{'N':>4} | {'model':<6} | {'constraints':>11} | {'build (s)':>9} | {'solve (s)':>9} | status")
    for n in sizes:
        for model_name in MODELS:
            constraints, build_s, solve_s, status = time_model(model_name, n)
            print(f"{n:>4} | {model_name:<6} | {constraints:>11} | {build_s:>9.3f} | {solve_s:>9.3f} | {status}", flush=True)
