"""The first of the two structures generation returns: the maze as a graph.

Every cell is a node holding the neighbours it has a door to. A door is
recorded at both of its ends, and a wall is recorded nowhere -- it is simply a
door that was never opened. A cell has four sides, so a node never holds more
than four neighbours.

Once a generator has finished the graph is a spanning tree of the grid:
width * height - 1 doors, and exactly one simple path between any two cells.
"""

from __future__ import annotations

from cell import Cell


class Maze:
    def __init__(self, width: int, height: int) -> None:
        """A maze of width x height cells with no doors. Raises ValueError if
        either dimension is below 1."""
        if width < 1 or height < 1:
            raise ValueError("a maze needs at least one cell each way")
        self.width = width
        self.height = height
        self._nodes: list[list[Cell]] = [[] for _ in range(width * height)]

    @property
    def cell_count(self) -> int:
        return self.width * self.height

    def door_count(self) -> int:
        """Number of doors, each counted once."""
        # every door is recorded at both of its ends
        return sum(len(node) for node in self._nodes) // 2

    def contains(self, c: Cell) -> bool:
        return 0 <= c.x < self.width and 0 <= c.y < self.height

    def index(self, c: Cell) -> int:
        """A dense index in [0, cell_count) for c, so that an algorithm can hold
        one entry per cell in a flat list. Requires contains(c)."""
        return c.y * self.width + c.x

    def has_door(self, a: Cell, b: Cell) -> bool:
        """True when a door joins a and b. Safe to ask about any pair."""
        return self.contains(a) and self.contains(b) and b in self._nodes[self.index(a)]

    def open_door(self, a: Cell, b: Cell) -> bool:
        """Opens a door between two adjacent cells of the maze. Returns False
        and changes nothing if either cell is outside, if they do not share a
        side, or if the door is already open: a generator that opens one twice
        has a bug, and silence would hide it."""
        if not (self.contains(a) and self.contains(b)):
            return False
        if not a.adjacent(b) or self.has_door(a, b):
            return False
        self._nodes[self.index(a)].append(b)
        self._nodes[self.index(b)].append(a)
        return True

    def neighbours(self, c: Cell) -> list[Cell]:
        """The cells c has a door to, in the order the doors were opened. The
        list belongs to the maze: read it, do not change it. Requires
        contains(c)."""
        return self._nodes[self.index(c)]
