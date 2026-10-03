"""A cell of the grid, addressed by column x and row y, both counted from 0 at
the upper-left corner.

Coordinates are reachable by index as well as by name, so that code working on
"the axis being cut" needs no separate case per axis: axis 0 is x, axis 1 is y,
and 1 - axis is the other one.
"""

from __future__ import annotations

from typing import NamedTuple


class Cell(NamedTuple):
    x: int
    y: int

    def on(self, axis: int) -> int:
        """Coordinate on the given axis. Requires axis to be 0 or 1."""
        return self[axis]

    def with_(self, axis: int, value: int) -> Cell:
        """A copy with its axis coordinate replaced. Requires axis 0 or 1."""
        return Cell(value, self.y) if axis == 0 else Cell(self.x, value)

    @staticmethod
    def at(axis: int, along: int, across: int) -> Cell:
        """The cell whose axis coordinate is along and the other one across."""
        return Cell(along, across) if axis == 0 else Cell(across, along)

    def adjacent(self, other: Cell) -> bool:
        """True when the two cells share a side, the only way a door can join
        them."""
        return abs(self.x - other.x) + abs(self.y - other.y) == 1
