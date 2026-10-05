"""The second of the two structures generation returns: the maze as a binary
tree.

Each division of a region creates one node, which records where its wall went
and where its single door was left, and whose two children are the two
sub-mazes the division created. A leaf is a corridor -- a region one cell
thick -- which admits exactly one spanning tree and so was laid down whole.

Every cell therefore has an address: the sequence of turns from the root to the
leaf whose region contains it.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from cell import Cell


@dataclass(eq=False)
class RegionNode:
    upper_left: Cell
    lower_right: Cell
    parent: RegionNode | None = field(default=None, repr=False)

    # Internal nodes only. axis is the axis the wall cut (0 for x, 1 for y),
    # wall the boundary it sat on, door the place on the other axis where its
    # single door was left. axis is -1 on a leaf.
    axis: int = -1
    wall: int = 0
    door: int = 0

    left: RegionNode | None = None
    right: RegionNode | None = None

    def is_leaf(self) -> bool:
        return self.left is None

    def holds(self, c: Cell) -> bool:
        """True when c lies inside the node's rectangle. This is the whole of
        the address test: it reads no cell of the maze."""
        return (self.upper_left.x <= c.x <= self.lower_right.x
                and self.upper_left.y <= c.y <= self.lower_right.y)

    def door_cells(self) -> tuple[Cell, Cell]:
        """The two cells the node's door joins, the first in its left child.
        Requires an internal node."""
        return (Cell.at(self.axis, self.wall, self.door),
                Cell.at(self.axis, self.wall + 1, self.door))

    def leaf_count(self) -> int:
        """Number of leaves, which is the number of corridors the generator
        stopped at. A tree with L leaves has L-1 internal nodes."""
        if self.is_leaf():
            return 1
        return self.left.leaf_count() + self.right.leaf_count()

    def depth(self) -> int:
        """Longest root-to-leaf path, counting edges: the depth of the
        recursion that built the maze, and so the stack it needed."""
        if self.is_leaf():
            return 0
        return 1 + max(self.left.depth(), self.right.depth())

    def leaf_holding(self, c: Cell) -> RegionNode | None:
        """The leaf whose region contains c, found by descending from this
        node. None if this node does not contain c at all."""
        if not self.holds(c):
            return None
        node = self
        while not node.is_leaf():
            node = node.left if node.left.holds(c) else node.right
        return node
