"""The boards the report argues on: a family where the current order's cost grows without bound, and one where the nearest-hole rule loses.

Each family comes with the hand-made tour its proof compares against, so the ratio can be measured
on boards far beyond the reach of the exact solver.
"""
from board import Board, Tour


def two_column_board(rows: int, gap: float) -> Board:
    """`rows` holes, one per row at height 0, 1, ..., rows - 1, alternating between a left column (x = 0) and a right one (x = gap).

    Drilled from the top, every move crosses the gap, so the order costs at least (rows - 1) * gap;
    a tour that runs down one column and up the other costs at most 2 * rows + 2 * gap (report, section 2).
    """
    return [(0.0 if row % 2 == 0 else gap, float(row)) for row in range(rows)]


def column_tour(board: Board) -> Tour:
    """Down the left column (x minimal) from the top, then up the right column from the bottom: the proof's comparison tour.

    Works on any board with holes in two columns; returns the hole indices in that order.
    """
    left = min(x for x, _ in board)
    left_column = sorted((i for i, (x, _) in enumerate(board) if x == left), key=lambda i: board[i][1])
    right_column = sorted((i for i, (x, _) in enumerate(board) if x != left), key=lambda i: -board[i][1])
    return left_column + right_column


def doubling_column_board(count: int) -> Board:
    """`count` holes in one column, at heights 0, 1, -3, 7, -15, ...: the i-th at (-1)^(i+1) * (2^i - 1).

    From the hole at height 0, the nearest unvisited hole is always the next one of the list, on the
    other side of the start and nearly twice as far: the nearest-hole rule zigzags across the whole
    column and ends with a return over its full span (report, section 3). The heights are distinct in
    distance, so the rule never has to break a tie.
    """
    return [(0.0, float((-1) ** (i + 1) * (2 ** i - 1))) for i in range(count)]


def sweep_tour(board: Board) -> Tour:
    """The holes of a one-column board from the lowest height to the highest: on a line, no closed tour is shorter than twice the span."""
    return sorted(range(len(board)), key=lambda i: board[i][1])
