"""Checks of the properties a finished maze is required to have. They are kept
apart from the generator on purpose: a generator that checked its own work
would only ever confirm its own assumptions."""

from __future__ import annotations

from cell import Cell
from maze import Maze


def is_connected(maze: Maze) -> bool:
    """True when every cell is reachable from every other."""
    origin = Cell(0, 0)
    seen = [False] * maze.cell_count
    seen[maze.index(origin)] = True
    stack = [origin]
    reached = 1
    while stack:
        for nxt in maze.neighbours(stack.pop()):
            index = maze.index(nxt)
            if not seen[index]:
                seen[index] = True
                reached += 1
                stack.append(nxt)
    return reached == maze.cell_count


def is_spanning_tree(maze: Maze) -> bool:
    """True when the maze is a spanning tree of the grid: connected, and one
    door fewer than it has cells. Together those imply acyclic."""
    return maze.door_count() + 1 == maze.cell_count and is_connected(maze)


def max_doors_per_cell(maze: Maze) -> int:
    """Largest number of doors on any one cell. Can never exceed 4."""
    return max(len(maze.neighbours(Cell(x, y)))
               for y in range(maze.height) for x in range(maze.width))
