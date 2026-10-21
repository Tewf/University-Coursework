"""Print the report's tables: every order's length on random boards, its ratio to the tree bound and to the optimum, and the two families.

Run: python benchmark.py  (a few seconds; lengths and ratios depend on the seed only, seconds on the machine)
"""
import random
import statistics
import time

from board import random_board, tour_length
from families import column_tour, doubling_column_board, sweep_tour, two_column_board
from tours import christofides, double_tree, held_karp, intern_order, mst_lower_bound, nearest_neighbour

# --- Tunables ------------------------------------------------------------
SEED = 2025
LARGE_HOLES = 100           # the handout's order of magnitude
LARGE_BOARDS = 20
SMALL_HOLES = 10            # where held_karp still answers in seconds
SMALL_BOARDS = 20
INTERN_ROWS = (4, 8, 16, 32, 64, 128)
DOUBLING_HOLES = (4, 6, 8, 10, 12)
ORDERS = (("current order", intern_order), ("nearest hole", nearest_neighbour),
          ("double tree", double_tree), ("christofides", christofides))


def timed(order, board):
    """The tour `order` gives on `board` and the seconds it took."""
    start = time.perf_counter()
    tour = order(board)
    return tour, time.perf_counter() - start


def large_boards(generator: random.Random) -> None:
    print(f"{LARGE_BOARDS} random boards of {LARGE_HOLES} holes on the unit square: ratio to the tree bound, mean (worst), and mean seconds")
    print("order | length | length / tree | seconds")
    boards = [random_board(LARGE_HOLES, generator) for _ in range(LARGE_BOARDS)]
    bounds = [mst_lower_bound(board) for board in boards]
    for name, order in ORDERS:
        lengths, ratios, seconds = [], [], []
        for board, bound in zip(boards, bounds):
            tour, elapsed = timed(order, board)
            lengths.append(tour_length(board, tour))
            ratios.append(lengths[-1] / bound)
            seconds.append(elapsed)
        print(f"{name} | {statistics.mean(lengths):.2f} | {statistics.mean(ratios):.3f} ({max(ratios):.3f})"
              f" | {statistics.mean(seconds):.4f}")
    print(f"tree bound | {statistics.mean(bounds):.2f} | 1 | -")


def small_boards(generator: random.Random) -> None:
    print(f"\n{SMALL_BOARDS} random boards of {SMALL_HOLES} holes: ratio to the optimum, mean (worst), and how often the order is optimal")
    print("order | length / optimum | optimal boards")
    boards = [random_board(SMALL_HOLES, generator) for _ in range(SMALL_BOARDS)]
    start = time.perf_counter()
    optima = [tour_length(board, held_karp(board)) for board in boards]
    exact_seconds = (time.perf_counter() - start) / SMALL_BOARDS
    for name, order in ORDERS:
        ratios = [tour_length(board, order(board)) / optimum for board, optimum in zip(boards, optima)]
        print(f"{name} | {statistics.mean(ratios):.3f} ({max(ratios):.3f}) | {sum(r < 1 + 1e-9 for r in ratios)}")
    print(f"tree bound | {statistics.mean(mst_lower_bound(b) / o for b, o in zip(boards, optima)):.3f} | -")
    print(f"exact (held_karp): {exact_seconds:.3f} s per board")


def families() -> None:
    print("\nTwo columns, gap = rows: the current order against the column tour")
    print("rows | current order | column tour | ratio | (rows - 1) / 4")
    for rows in INTERN_ROWS:
        board = two_column_board(rows, gap=float(rows))
        current, column = tour_length(board, intern_order(board)), tour_length(board, column_tour(board))
        print(f"{rows} | {current:.1f} | {column:.1f} | {current / column:.2f} | {(rows - 1) / 4:.2f}")
    print("\nDoubling column: the nearest-hole rule against the sweep")
    print("holes | nearest hole | sweep | ratio")
    for holes in DOUBLING_HOLES:
        board = doubling_column_board(holes)
        nearest, sweep = tour_length(board, nearest_neighbour(board)), tour_length(board, sweep_tour(board))
        print(f"{holes} | {nearest:.0f} | {sweep:.0f} | {nearest / sweep:.3f}")


def main() -> None:
    generator = random.Random(SEED)
    large_boards(generator)
    small_boards(generator)
    families()


if __name__ == "__main__":
    main()
