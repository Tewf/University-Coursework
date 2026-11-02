"""Generates the evaluation's random instances with the course's own generator, seeded.

provided-files/instance_generator.py draws coordinates with random.random() and no
seed; seeding the random module before each call makes the files reproducible.
Writes instances/small-<n>-<i>.tsp for Held-Karp's range and instances/large-<n>-<i>.tsp
for the heuristics. Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "provided-files"))
from instance_generator import create_benchmark  # noqa: E402

SMALL_SIZES = range(6, 25, 2)               # where Held-Karp runs on this machine
LARGE_SIZES = [50, 100, 200, 500, 1000, 2000]
INSTANCES_PER_SIZE = 3
SEED = 2026


def main() -> None:
    folder = HERE / "instances"
    for prefix, sizes in (("small", SMALL_SIZES), ("large", LARGE_SIZES)):
        for n in sizes:
            random.seed(SEED * 10000 + n)
            create_benchmark(str(folder), f"{prefix}-{n}", nb_inst=INSTANCES_PER_SIZE, instance_size=n)
    # One instance at Held-Karp's limit on the reference machine, timed alone
    # (reference-machines.md): run.sh does not run it.
    random.seed(27)
    create_benchmark(str(folder), "limit-27", nb_inst=1, instance_size=27)


if __name__ == "__main__":
    main()
