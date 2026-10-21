"""Check every drilling order against what the report proves about it.

Run: python tests.py  (prints the number of checks, exits non-zero on failure; about ten seconds)
"""
import random
from itertools import permutations

from board import distance, is_tour, random_board, tour_length
from families import column_tour, doubling_column_board, sweep_tour, two_column_board
from spanning_tree import adjacency, prim, tree_edges, tree_weight
from tours import christofides, double_tree, held_karp, intern_order, nearest_neighbour
from walks import euler_walk, shortcut

# --- Tunables ------------------------------------------------------------
RANDOM_SEED = 2025
RANDOM_BOARDS = 40          # boards per size below
SIZES = (2, 5, 9)           # held_karp runs on all of them; brute force on the smallest two
BRUTE_FORCE_UP_TO = 7
LARGE_BOARD = 60            # the bound against the tree, where the exact tour is out of reach
INTERN_ROWS = (4, 8, 16, 32)
DOUBLING_HOLES = (4, 5, 6, 8)


def brute_force(board):
    """The shortest tour by trying every order from hole 0: the oracle for held_karp on tiny boards."""
    return min(([0, *order] for order in permutations(range(1, len(board)))),
               key=lambda tour: tour_length(board, tour))


def check_tree(board, parent) -> int:
    """The cut property on every tree edge: no edge across the cut the edge defines is lighter (CLRS, Theorem 23.1)."""
    count, edges = len(board), tree_edges(parent)
    assert len(edges) == count - 1 and len(set(sum(edges, ()))) == count
    for u, v in edges:
        others = adjacency(count, [e for e in edges if e != (u, v)])
        side, stack = {u}, [u]
        while stack:
            for w in others[stack.pop()]:
                if w not in side:
                    side.add(w)
                    stack.append(w)
        lightest = min(distance(board[a], board[b]) for a in side for b in range(count) if b not in side)
        assert distance(board[u], board[v]) <= lightest + 1e-9, (u, v)
    return count - 1


def check_board(board, exact: bool) -> int:
    """Every order is a tour; the approximations meet their bounds, against the tree always and against the optimum when `exact`."""
    count, parent = len(board), prim(board)
    checks = check_tree(board, parent)
    walk = euler_walk(adjacency(count, tree_edges(parent)), 0)
    assert len(walk) == 2 * (count - 1) + 1 and is_tour(shortcut(walk), count)
    lengths = {}
    for name, order in (("intern", intern_order), ("nearest", nearest_neighbour),
                        ("double tree", double_tree), ("christofides", christofides)):
        tour = order(board)
        assert is_tour(tour, count), (name, tour)
        lengths[name] = tour_length(board, tour)
        checks += 1
    bound = tree_weight(board, parent)
    assert lengths["double tree"] <= 2 * bound + 1e-9
    assert lengths["christofides"] <= 1.5 * 2 * bound + 1e-9
    if exact:
        optimum = tour_length(board, held_karp(board))
        assert bound <= optimum + 1e-9
        assert all(length >= optimum - 1e-9 for length in lengths.values())
        assert lengths["double tree"] <= 2 * optimum + 1e-9
        assert lengths["christofides"] <= 1.5 * optimum + 1e-9
        if count <= BRUTE_FORCE_UP_TO:
            assert abs(optimum - tour_length(board, brute_force(board))) < 1e-9
        checks += 5
    return checks + 3


def main() -> None:
    generator = random.Random(RANDOM_SEED)
    checks = 0
    for size in SIZES:
        for _ in range(RANDOM_BOARDS):
            checks += check_board(random_board(size, generator), exact=True)
    checks += check_board(random_board(LARGE_BOARD, generator), exact=False)
    # The current order's ratio to a tour grows with the board (report, Proposition 1).
    ratios = []
    for rows in INTERN_ROWS:
        board = two_column_board(rows, gap=float(rows))
        ratios.append(tour_length(board, intern_order(board)) / tour_length(board, column_tour(board)))
        assert ratios[-1] >= (rows - 1) / 4
    assert ratios == sorted(ratios) and ratios[-1] > 2 * ratios[0]
    checks += len(ratios) + 1
    # The nearest-hole rule is not optimal (report, Proposition 2); the sweep is the optimum on a line.
    for holes in DOUBLING_HOLES:
        board = doubling_column_board(holes)
        nearest, sweep = tour_length(board, nearest_neighbour(board)), tour_length(board, sweep_tour(board))
        assert nearest == 2 ** (holes + 1) - 2 * holes - 2 and sweep == 3 * 2 ** (holes - 1) - 4
        assert nearest > sweep and abs(sweep - tour_length(board, held_karp(board))) < 1e-9
        checks += 2
    print(f"{checks} checks passed")


if __name__ == "__main__":
    main()
