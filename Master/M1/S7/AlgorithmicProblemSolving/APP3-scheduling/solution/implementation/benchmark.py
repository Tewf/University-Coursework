"""Print the report's tables: the cost of the exact solver and of the greedy, and how far the greedy falls.

Run: python benchmark.py  (a few seconds; timings depend on the machine, counts do not)
"""

import random
import statistics
import time

from scheduling import (MAX_COURSES, MAX_PREPARATION, MAX_STUDENTS, MAX_TIME,
                        first_fit_family, greedy_rooms, minimum_rooms, random_instance,
                        simultaneous_slots, slots)

SEED = 2025
SIZES = (5, 10, 20, 50, 100)
INSTANCES_PER_SIZE = 100
TIMED_INSTANCES = 5
PREPARATIONS = (0, 10, 50, 200)   # the longest preparation time drawn, against a day of 1000
FAMILY_SIZES = (1, 2, 5, 10, 20, 49)   # 2k + 2 courses, so k = 49 is the handout's N = 100


def median_seconds(solver, instance, repeats: int = TIMED_INSTANCES) -> float:
    """Median wall time of solver(instance) over `repeats` runs."""
    times = []
    for _ in range(repeats):
        start = time.perf_counter()
        solver(instance)
        times.append(time.perf_counter() - start)
    return statistics.median(times)


def cost_table(generator: random.Random) -> None:
    print("N | slots | exact s | greedy s | bound s")
    for n in SIZES:
        instance = random_instance(generator, n)
        print(f"{n} | {sum(slots(instance))} | {median_seconds(minimum_rooms, instance):.4g}"
              f" | {median_seconds(greedy_rooms, instance):.4g}"
              f" | {median_seconds(simultaneous_slots, instance):.4g}")
    # The handout's extremes: a million room-slots, since capacity 1 makes every student a slot.
    extreme = random_instance(generator, MAX_COURSES, 1, MAX_TIME, MAX_TIME // 10, MAX_STUDENTS, MAX_PREPARATION)
    print(f"{MAX_COURSES} (extreme) | {sum(slots(extreme))} | {median_seconds(minimum_rooms, extreme):.4g}"
          f" | {median_seconds(greedy_rooms, extreme):.4g}"
          f" | {median_seconds(simultaneous_slots, extreme):.4g}")


def greedy_table(generator: random.Random) -> None:
    print("\nN | max prep | instances | greedy wrong | worst greedy/exact | mean greedy/exact"
          " | bound tight | worst exact/bound")
    for n in SIZES:
        for preparation in PREPARATIONS:
            wrong, ratios, tight, gaps = 0, [], 0, []
            for _ in range(INSTANCES_PER_SIZE):
                instance = random_instance(generator, n, max_preparation=preparation)
                exact, greedy, bound = minimum_rooms(instance), greedy_rooms(instance), simultaneous_slots(instance)
                wrong += greedy > exact
                ratios.append(greedy / exact)
                tight += bound == exact
                gaps.append(exact / bound)
            print(f"{n} | {preparation} | {INSTANCES_PER_SIZE} | {100 * wrong / INSTANCES_PER_SIZE:.0f}%"
                  f" | {max(ratios):.3f} | {statistics.mean(ratios):.3f}"
                  f" | {100 * tight / INSTANCES_PER_SIZE:.0f}% | {max(gaps):.2f}")


def family_table() -> None:
    print("\nk | courses | exact | greedy | greedy/exact")
    for k in FAMILY_SIZES:
        family = first_fit_family(k)
        exact, greedy = minimum_rooms(family), greedy_rooms(family)
        print(f"{k} | {family.courses} | {exact} | {greedy} | {greedy / exact:.1f}")


if __name__ == "__main__":
    generator = random.Random(SEED)
    cost_table(generator)
    greedy_table(generator)
    family_table()
