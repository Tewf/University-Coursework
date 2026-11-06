"""Check the exact solver against the samples and the brute force, and the greedy against both.

Run: python tests.py  (prints the number of checks, exits non-zero on failure)
"""

import random

from max_flow import FlowNetwork
from scheduling import (brute_force_rooms, build_network, can_follow, first_fit_family,
                        greedy_rooms, minimum_rooms, parse_instance, random_instance,
                        simultaneous_slots, slots)

# The handout's three instances and their expected outputs.
SAMPLES = [
    ("1 5\n1 60 12\n0", 3),
    ("4 1\n1 100 10\n50 130 3\n150 200 15\n80 170 7\n"
     "0 2 3 4\n5 0 7 8\n9 10 0 12\n13 14 15 0", 22),
    ("2 1\n1 10 1\n12 20 1\n0 2\n5 0", 2),
]
RANDOM_SEED = 2025
TINY_INSTANCES = 400          # against the brute force: at most 5 courses, few slots
TINY_COURSES = (1, 5)
TINY_CAPACITY, TINY_STUDENTS = 3, 6   # at most 2 slots per course
TINY_HORIZON, TINY_LENGTH, TINY_PREPARATION = 40, 15, 10
LARGER_INSTANCES = 100        # exact between its bounds, flow against its cut
LARGER_COURSES = (5, 40)
FAMILY_SIZES = range(1, 8)


def check_bounds(instance) -> int:
    """Assert lower bound <= exact <= greedy <= total slots, and that the flow equals its cut."""
    exact = minimum_rooms(instance)
    assert simultaneous_slots(instance) <= exact <= greedy_rooms(instance) <= sum(slots(instance)), instance
    network, source, target = build_network(instance)
    value = network.max_flow(source, target)
    assert value == network.cut_capacity(network.source_side(source)), instance
    return 2


def main() -> None:
    checks = 0
    for text, expected in SAMPLES:
        instance = parse_instance(text)
        assert minimum_rooms(instance) == expected, (text, expected)
        checks += 1 + check_bounds(instance)
    third = parse_instance(SAMPLES[2][0])
    # The inclusive end: course 2 starts at 12, the room is free at 11, preparation 2 ends at 13.
    assert not can_follow(third, 0, 1) and not can_follow(third, 1, 0)
    checks += 1
    generator = random.Random(RANDOM_SEED)
    for _ in range(TINY_INSTANCES):
        instance = random_instance(generator, generator.randint(*TINY_COURSES), TINY_CAPACITY,
                                   TINY_HORIZON, TINY_LENGTH, TINY_STUDENTS, TINY_PREPARATION)
        assert minimum_rooms(instance) == brute_force_rooms(instance), instance
        checks += 1 + check_bounds(instance)
    for _ in range(LARGER_INSTANCES):
        checks += check_bounds(random_instance(generator, generator.randint(*LARGER_COURSES)))
    for gadgets in FAMILY_SIZES:
        family = first_fit_family(gadgets)
        assert minimum_rooms(family) == 2 and greedy_rooms(family) == gadgets + 2, gadgets
        checks += 1
    # Without preparation times the greedy meets the lower bound (the report measures the same, Table 2).
    for _ in range(LARGER_INSTANCES):
        instance = random_instance(generator, generator.randint(*LARGER_COURSES), max_preparation=0)
        assert greedy_rooms(instance) == simultaneous_slots(instance) == minimum_rooms(instance), instance
        checks += 1
    # The flow itself, on a hand-checked network: the cut {s} has capacity 30 and a flow of 30 exists.
    network = FlowNetwork()
    for u, v, c in [("s", "a", 20), ("s", "b", 10), ("a", "b", 5), ("a", "c", 15), ("b", "c", 15),
                    ("b", "d", 10), ("c", "t", 15), ("c", "d", 5), ("d", "t", 20)]:
        network.add_edge(u, v, c)
    assert network.max_flow("s", "t") == 30
    checks += 1
    print(f"{checks} checks passed")


if __name__ == "__main__":
    main()
