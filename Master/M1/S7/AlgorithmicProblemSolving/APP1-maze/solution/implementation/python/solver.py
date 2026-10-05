"""The route to the exit, found on either output: Dijkstra (or A*) on the
graph, or the common-ancestor descent on the region tree."""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum

from cell import Cell
from maze import Maze
from region_tree import RegionNode


class Heuristic(Enum):
    """Which distance to the exit the graph search consults."""
    NONE = "none"            # no estimate: cost so far is the only guide
    MANHATTAN = "manhattan"  # |dx| + |dy|, the steps needed on an empty grid
    EUCLIDEAN = "euclidean"  # straight-line distance


class HeuristicUse(Enum):
    """How much weight that estimate is given. TIE_BREAK orders cells reached
    at equal cost and changes no computed distance; PRIORITY adds it to the
    cost, which is A*."""
    TIE_BREAK = "tie-break"
    PRIORITY = "priority"


@dataclass
class Route:
    """A route, and what it cost to find.

    Every solver here returns the same cells -- the maze is a spanning tree, so
    there is only one route -- so `examined` is what separates them: cells
    settled by the graph search, or tree nodes visited by the tree search.
    `cells` runs from the start to the exit, and is empty when the exit was not
    reached."""
    cells: list[Cell] = field(default_factory=list)
    examined: int = 0

    @property
    def steps(self) -> int:
        """Doors crossed, one fewer than the cells on the route."""
        return max(len(self.cells) - 1, 0)


# --------------------------------------------------------- a binary min-heap

class _Heap:
    """The C version's heap, sift for sift, rather than heapq: items equal on
    (priority, estimate) leave in an order that depends on the sift rule, and
    the cells-examined counts depend on that order. Keeping the rule keeps the
    three versions' counts identical. Items are (priority, estimate, distance,
    cell); only the first two are compared."""

    def __init__(self) -> None:
        self._items: list[tuple[float, float, int, Cell]] = []

    def __bool__(self) -> bool:
        return bool(self._items)

    def push(self, item: tuple[float, float, int, Cell]) -> None:
        items = self._items
        items.append(item)
        i = len(items) - 1
        key = item[:2]
        while i > 0:
            parent = (i - 1) // 2
            if not key < items[parent][:2]:
                break
            items[i] = items[parent]
            i = parent
        items[i] = item

    def pop(self) -> tuple[float, float, int, Cell]:
        items = self._items
        best = items[0]
        last = items.pop()
        count = len(items)
        key = last[:2]
        i = 0
        while True:
            left = 2 * i + 1
            smallest = i
            if left < count and items[left][:2] < key:
                smallest = left
            if left + 1 < count and items[left + 1][:2] < (key if smallest == i else items[left][:2]):
                smallest = left + 1
            if smallest == i:
                break
            items[i] = items[smallest]
            i = smallest
        if count > 0:
            items[i] = last
        return best


# ---------------------------------------------------------- the graph search

def _estimate_to(c: Cell, exit_cell: Cell, heuristic: Heuristic) -> float:
    dx = float(c.x - exit_cell.x)
    dy = float(c.y - exit_cell.y)
    if heuristic is Heuristic.MANHATTAN:
        return abs(dx) + abs(dy)
    if heuristic is Heuristic.EUCLIDEAN:
        return math.sqrt(dx * dx + dy * dy)
    return 0.0


def solve_on_graph(maze: Maze, start: Cell, exit_cell: Cell,
                   heuristic: Heuristic, use: HeuristicUse) -> Route:
    """Dijkstra's algorithm over the maze graph, every door one step.

    With Heuristic.NONE this is Dijkstra unadorned. Both estimates are
    admissible on this graph, so the route returned is a shortest one under
    every setting. Returns an empty route if either cell is outside the grid.
    """
    route = Route()
    if not (maze.contains(start) and maze.contains(exit_cell)):
        return route
    priority = use is HeuristicUse.PRIORITY
    distance = [-1] * maze.cell_count  # -1: not reached
    parent: list[Cell | None] = [None] * maze.cell_count
    settled = [False] * maze.cell_count
    heap = _Heap()

    h = _estimate_to(start, exit_cell, heuristic)
    distance[maze.index(start)] = 0
    parent[maze.index(start)] = start
    heap.push((h if priority else 0.0, h, 0, start))

    while heap:
        _, _, so_far, here_cell = heap.pop()
        here = maze.index(here_cell)
        if settled[here]:
            continue  # a stale copy left by an earlier relaxation
        settled[here] = True
        route.examined += 1
        if here_cell == exit_cell:
            break
        through = so_far + 1  # one door, one step
        for nxt in maze.neighbours(here_cell):
            there = maze.index(nxt)
            if 0 <= distance[there] <= through:
                continue
            distance[there] = through
            parent[there] = here_cell
            estimate = _estimate_to(nxt, exit_cell, heuristic)
            heap.push((through + estimate if priority else float(through),
                       estimate, through, nxt))

    if distance[maze.index(exit_cell)] < 0:
        return route
    walk = exit_cell
    route.cells.append(walk)
    while walk != start:
        walk = parent[maze.index(walk)]
        route.cells.append(walk)
    route.cells.reverse()
    return route


# ----------------------------------------------------------- the tree search

@dataclass
class TreeBranching:
    """How a run of the tree search branched. At each division either both
    endpoints fell on one side, and half the region was discarded in one step,
    or they were separated and both halves had to be entered. The ratio decides
    the cost: T(m) = (1 + two_way/(one_way+two_way)) T(m/2)."""
    one_way: int = 0
    two_way: int = 0


def _append_corridor(out: list[Cell], a: Cell, b: Cell) -> None:
    """Appends the cells from a to b, excluding a, along a corridor: the region
    is one cell thick, so they differ on at most one axis."""
    x, y = a
    while (x, y) != b:
        if x != b.x:
            x += 1 if x < b.x else -1
        else:
            y += 1 if y < b.y else -1
        out.append(Cell(x, y))


def _route_in_region(node: RegionNode, a: Cell, b: Cell, route: Route,
                     branching: TreeBranching | None) -> None:
    route.examined += 1
    if node.is_leaf():
        _append_corridor(route.cells, a, b)
        return
    near_side, far_side = node.door_cells()
    for side in (node.left, node.right):
        if side.holds(a) and side.holds(b):
            if branching is not None:
                branching.one_way += 1
            _route_in_region(side, a, b, route, branching)
            return
    # Separated, so the door is on the route.
    if branching is not None:
        branching.two_way += 1
    if node.left.holds(a):
        _route_in_region(node.left, a, near_side, route, branching)
        route.cells.append(far_side)
        _route_in_region(node.right, far_side, b, route, branching)
    else:
        _route_in_region(node.right, a, far_side, route, branching)
        route.cells.append(near_side)
        _route_in_region(node.left, near_side, b, route, branching)


def solve_on_tree(root: RegionNode, start: Cell, exit_cell: Cell,
                  branching: TreeBranching | None = None) -> Route:
    """The same route, read off the binary tree instead.

    A division's door lies on the route exactly when that division separates
    the two endpoints, and that is decided by comparing coordinates against a
    rectangle -- so the maze graph is never consulted. Returns an empty route
    if either cell lies outside the tree's region.
    """
    route = Route()
    if not (root.holds(start) and root.holds(exit_cell)):
        return route
    route.cells.append(start)
    _route_in_region(root, start, exit_cell, route, branching)
    return route
