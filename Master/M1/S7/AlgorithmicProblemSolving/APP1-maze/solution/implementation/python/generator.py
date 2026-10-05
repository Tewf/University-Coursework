"""Random maze generation by recursive division, filling both outputs at once."""

from __future__ import annotations

from dataclasses import dataclass

from cell import Cell
from maze import Maze
from region_tree import RegionNode

_MASK = (1 << 64) - 1  # Python integers are unbounded; C's wrap at 64 bits


class _Random:
    """xorshift64*, so that a run depends on its seed and on nothing else, and
    one seed gives one maze in the C, C++ and Python versions alike -- the
    standard `random` module would give a different maze from the same seed."""

    def __init__(self, seed: int) -> None:
        # A zero seed would leave xorshift stuck at zero for ever.
        self._state = (seed * 6364136223846793005 + 1442695040888963407) & _MASK

    def next(self) -> int:
        x = self._state
        x ^= x >> 12
        x ^= (x << 25) & _MASK
        x ^= x >> 27
        self._state = x
        return (x * 2685821657736338717) & _MASK

    def between(self, low: int, high: int) -> int:
        """Uniform in the inclusive range [low, high]. Requires low <= high."""
        return low + self.next() % (high - low + 1)


@dataclass
class Labyrinth:
    """What one generation produced. The two fields are the same maze seen
    twice: the graph a cell-by-cell search walks, and the binary tree that
    records how it was built. Neither is derived from the other -- the
    generator fills both as it goes, at no extra asymptotic cost."""
    graph: Maze
    tree: RegionNode


def _span_corridor(maze: Maze, p: Cell, q: Cell) -> None:
    """Opens the doors of a region one cell thick, joining its cells end to
    end. One of the two loops is empty by construction."""
    for x in range(p.x, q.x):
        maze.open_door(Cell(x, p.y), Cell(x + 1, p.y))
    for y in range(p.y, q.y):
        maze.open_door(Cell(p.x, y), Cell(p.x, y + 1))


def _divide(maze: Maze, rng: _Random, p: Cell, q: Cell,
            parent: RegionNode | None) -> RegionNode:
    node = RegionNode(p, q, parent)
    if p.x == q.x or p.y == q.y:  # a corridor: nothing left to decide
        _span_corridor(maze, p, q)
        return node

    # Both sides are at least two cells, so both axes admit a wall. The three
    # draws stay in this order: it is what makes a seed portable across the
    # versions.
    axis = rng.between(0, 1)
    other = 1 - axis
    node.axis = axis
    node.wall = rng.between(p.on(axis), q.on(axis) - 1)
    node.door = rng.between(p.on(other), q.on(other))
    maze.open_door(*node.door_cells())

    node.left = _divide(maze, rng, p, q.with_(axis, node.wall), node)
    node.right = _divide(maze, rng, p.with_(axis, node.wall + 1), q, node)
    return node


def generate_labyrinth(width: int, height: int, seed: int) -> Labyrinth:
    """Builds a random maze on width x height cells by recursive division.

    A region thicker than one cell in both directions is cut by a full wall
    across a randomly chosen axis; the wall carries a single door, and the two
    halves are divided the same way. A region one cell thick is a corridor,
    laid down end to end, and the recursion stops.

    The graph returned is a spanning tree of the grid; seed (>= 0) makes a run
    reproducible. Raises ValueError if either dimension is below 1. Recursion
    depth is at most width + height, so Python's default limit holds up to
    roughly 450 x 450.
    """
    graph = Maze(width, height)
    tree = _divide(graph, _Random(seed), Cell(0, 0), Cell(width - 1, height - 1), None)
    return Labyrinth(graph, tree)
