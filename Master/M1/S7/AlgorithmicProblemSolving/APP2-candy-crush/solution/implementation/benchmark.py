"""Print the report's tables: the cost of each solver, and how far greedy falls.

Run: python benchmark.py  (under half a minute; timings depend on the machine,
call and iteration counts do not)
"""

import random
import statistics
import time
from itertools import product

from candy_stick import (solve_bottom_up, solve_exhaustive, solve_greedy,
                         solve_linear, solve_plain_recursion, solve_top_down)

SEED = 2025
REPEATS = 5
SLOW_LENGTHS = range(4, 23, 2)          # plain recursion and exhaustive search
DP_LENGTHS = (25, 50, 100, 200, 400, 800, 1600)
GREEDY_ENUMERATED_UP_TO = 16            # every stick of each length
GREEDY_RANDOM_LENGTH = 200
GREEDY_RANDOM_STICKS = 10_000
SOLVER_LENGTHS = (20, 200)
SOLVER_REPEATS = 21


def random_stick(generator: random.Random, length: int) -> str:
    return "".join(generator.choice("01") for _ in range(length))


def median_seconds(solver, stick: str, repeats: int = REPEATS) -> float:
    """Median wall time of solver(stick) over `repeats` runs."""
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        solver(stick)
        times.append(time.perf_counter() - start)
    return statistics.median(times)


def cost_table(generator: random.Random) -> None:
    print("N | recursion calls | recursion s | exhaustive s | bottom-up iters"
          " | bottom-up s | top-down calls")
    for length in SLOW_LENGTHS:
        stick = random_stick(generator, length)
        _, calls = solve_plain_recursion(stick)
        print(f"{length} | {calls} | {median_seconds(solve_plain_recursion, stick, 1):.4g}"
              f" | {median_seconds(solve_exhaustive, stick, 1):.4g}"
              f" | {solve_bottom_up(stick)[2]}"
              f" | {median_seconds(solve_bottom_up, stick):.4g}"
              f" | {solve_top_down(stick)[1]}")
    for length in DP_LENGTHS:
        stick = random_stick(generator, length)
        print(f"{length} | 2^{length} | - | - | {solve_bottom_up(stick)[2]}"
              f" | {median_seconds(solve_bottom_up, stick):.4g}"
              f" | {solve_top_down(stick)[1] if length <= 800 else '-'}")


def greedy_table(generator: random.Random) -> None:
    print("\nN | sticks | greedy wrong | % wrong | worst greedy/opt")
    for length in range(1, GREEDY_ENUMERATED_UP_TO + 1):
        wrong, worst = 0, 1.0
        for bits in product("01", repeat=length):
            stick = "".join(bits)
            optimum = solve_bottom_up(stick)[0]
            greedy = solve_greedy(stick)
            if greedy < optimum:
                wrong += 1
                worst = min(worst, greedy / optimum)
        total = 2 ** length
        print(f"{length} | {total} | {wrong} | {100 * wrong / total:.1f} | {worst:.3f}")
    ratios, wrong = [], 0
    for _ in range(GREEDY_RANDOM_STICKS):
        stick = random_stick(generator, GREEDY_RANDOM_LENGTH)
        optimum = solve_bottom_up(stick)[0]
        greedy = solve_greedy(stick)
        wrong += greedy < optimum
        ratios.append(greedy / optimum if optimum else 1.0)
    print(f"\nrandom N={GREEDY_RANDOM_LENGTH}, {GREEDY_RANDOM_STICKS} sticks:"
          f" greedy wrong on {100 * wrong / GREEDY_RANDOM_STICKS:.1f}%,"
          f" mean greedy/opt {statistics.mean(ratios):.3f},"
          f" worst {min(ratios):.3f}")


def solver_table(generator: random.Random) -> None:
    solvers = (solve_greedy, solve_top_down, solve_bottom_up, solve_linear)
    print("\nN | " + " | ".join(solver.__name__ for solver in solvers) + "  (seconds)")
    for length in SOLVER_LENGTHS:
        stick = random_stick(generator, length)
        print(f"{length} | " + " | ".join(
            f"{median_seconds(solver, stick, SOLVER_REPEATS):.3g}" for solver in solvers))


def main() -> None:
    generator = random.Random(SEED)
    cost_table(generator)
    greedy_table(generator)
    solver_table(generator)


if __name__ == "__main__":
    main()
