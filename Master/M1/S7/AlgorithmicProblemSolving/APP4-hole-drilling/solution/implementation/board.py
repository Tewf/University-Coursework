"""A board of holes as points of the plane, the distance between two holes, and the length of a drilling order.

A board is a list of holes, each a pair (x, y) of floats: x grows to the right and y grows
downward from the top edge, so the holes "on top" are those with the smallest y. The distance
between two holes is Euclidean, the straight line the drill head moves along. It satisfies the
triangle inequality, as every norm does (Minkowski's inequality), which the bounds of the report
rest on: a detour through a third hole is never shorter than the direct move.

A drilling order, or tour, is a list of the hole indices, each once. Its length counts the move
back from the last hole to the first, since the machine repeats the same pattern on the next board.
"""
import math
import random

Hole = tuple[float, float]
Board = list[Hole]
Tour = list[int]


def distance(a: Hole, b: Hole) -> float:
    """Euclidean distance between the holes `a` and `b`."""
    return math.hypot(a[0] - b[0], a[1] - b[1])


def tour_length(board: Board, tour: Tour) -> float:
    """Length of the closed tour `tour` on `board`: every move, the return to the first hole included.

    `tour` must be a permutation of range(len(board)); a board of one hole has length 0.
    """
    return sum(distance(board[tour[i]], board[tour[(i + 1) % len(tour)]]) for i in range(len(tour)))


def is_tour(tour: Tour, count: int) -> bool:
    """True when `tour` visits each of the `count` holes exactly once."""
    return sorted(tour) == list(range(count))


def random_board(count: int, generator: random.Random, width: float = 1.0, height: float = 1.0) -> Board:
    """`count` holes drawn uniformly on a `width` x `height` board, from the given generator (seed it for a repeatable board)."""
    return [(generator.uniform(0, width), generator.uniform(0, height)) for _ in range(count)]
