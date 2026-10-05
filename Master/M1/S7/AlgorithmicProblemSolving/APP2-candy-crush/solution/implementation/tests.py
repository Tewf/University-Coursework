"""Check every solver against the exhaustive search and against each other.

Run: python tests.py  (prints the number of checks, exits non-zero on failure)
"""

import random
from itertools import product

from candy_stick import (prefix_balance, recover_pieces, solve_bottom_up,
                         solve_exhaustive, solve_greedy, solve_linear,
                         solve_plain_recursion, solve_top_down)

SAMPLES = {"100110001010001": 9, "0010111101100000": 13}
EXHAUSTIVE_UP_TO = 12
RANDOM_STICKS = 2000
RANDOM_SEED = 2025


def check_one(stick: str, expected: int) -> int:
    """Assert every exact solver and the recovered pieces agree on `stick`."""
    value, cut, _ = solve_bottom_up(stick)
    assert value == expected, (stick, value, expected)
    assert solve_top_down(stick)[0] == expected, stick
    assert solve_linear(stick) == expected, stick
    pieces = recover_pieces(stick, cut)
    balance = prefix_balance(stick)
    assert all(balance[i] > balance[j] for j, i in pieces), stick
    assert sum(i - j for j, i in pieces) == expected, stick
    return 5


def main() -> None:
    checks = 0
    for stick, expected in SAMPLES.items():
        checks += check_one(stick, expected)
    for length in range(1, EXHAUSTIVE_UP_TO + 1):
        for bits in product("01", repeat=length):
            stick = "".join(bits)
            expected = solve_exhaustive(stick)
            checks += check_one(stick, expected)
            greedy = solve_greedy(stick)
            # Greedy sells every '1', so it is within a factor 1/2 (report §4).
            assert greedy <= expected <= 2 * greedy, stick
            checks += 1
            if length <= 10:
                value, calls = solve_plain_recursion(stick)
                assert value == expected and calls == 2 ** length, stick
                checks += 1
    generator = random.Random(RANDOM_SEED)
    for _ in range(RANDOM_STICKS):
        stick = "".join(generator.choice("01")
                        for _ in range(generator.randint(1, 200)))
        value = solve_bottom_up(stick)[0]
        assert value == solve_top_down(stick)[0] == solve_linear(stick), stick
        checks += 1
    print(f"{checks} checks passed")


if __name__ == "__main__":
    main()
