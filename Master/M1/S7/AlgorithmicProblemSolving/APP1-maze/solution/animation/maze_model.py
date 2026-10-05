"""The maze as data, for the animation: recursive division, the tree of divisions
it builds, and the traces of the two solvers the report compares.

Pure Python, no Manim here: the scenes read these records and draw them, so the
pictures show what the algorithms of the report actually do, step by step, and
nothing is placed by hand. The algorithms follow the report's pseudocode
(Divide, AStar, Route) line for line; only the recording differs."""

import heapq
import random
from dataclasses import dataclass, field


@dataclass(eq=False)   # identity, so a node can key a dict
class Node:
    """One node of the tree of divisions: a leaf is a corridor, an internal node
    a division with its axis, wall position and door position."""
    p: tuple            # upper-left cell (x, y), inclusive
    q: tuple            # lower-right cell (x, y), inclusive
    axis: int = -1      # 0 cuts along x (vertical wall), 1 along y; -1 for a leaf
    wall: int = 0       # the wall lies between coordinate `wall` and `wall + 1`
    door: int = 0       # the coordinate, on the other axis, of the one door
    left: "Node" = None
    right: "Node" = None
    depth: int = 0

    @property
    def is_leaf(self):
        return self.axis < 0

    def contains(self, cell):
        return self.p[0] <= cell[0] <= self.q[0] and self.p[1] <= cell[1] <= self.q[1]

    def door_cells(self):
        """The two cells the door joins, left-side cell first."""
        if self.axis == 0:
            return (self.wall, self.door), (self.wall + 1, self.door)
        return (self.door, self.wall), (self.door, self.wall + 1)


@dataclass
class Maze:
    width: int
    height: int
    root: Node
    doors: set = field(default_factory=set)     # frozenset({cell, cell}) per door
    divisions: list = field(default_factory=list)  # internal nodes, in the order drawn
    leaves: list = field(default_factory=list)     # corridors, in the order reached
    events: list = field(default_factory=list)     # ("division"|"corridor", node), as Divide ran
    number: dict = field(default_factory=dict)     # node -> its rank in that order, from 1

    def neighbours(self, cell):
        x, y = cell
        for other in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if frozenset((cell, other)) in self.doors:
                yield other

    def has_door(self, a, b):
        return frozenset((a, b)) in self.doors


def generate(width, height, seed):
    """Algorithm 1 of the report: Divide, with every draw taken from `seed`."""
    rng = random.Random(seed)
    maze = Maze(width, height, None)

    def link(a, b):
        maze.doors.add(frozenset((a, b)))

    def divide(p, q, depth):
        if p[0] == q[0] or p[1] == q[1]:
            cells = [(x, y) for y in range(p[1], q[1] + 1) for x in range(p[0], q[0] + 1)]
            for a, b in zip(cells, cells[1:]):
                link(a, b)
            leaf = Node(p, q, depth=depth)
            maze.leaves.append(leaf)
            maze.events.append(("corridor", leaf))
            maze.number[leaf] = len(maze.events)
            return leaf
        axis = rng.randint(0, 1)
        wall = rng.randint(p[axis], q[axis] - 1)
        door = rng.randint(p[1 - axis], q[1 - axis])
        node = Node(p, q, axis, wall, door, depth=depth)
        link(*node.door_cells())
        maze.divisions.append(node)
        maze.events.append(("division", node))
        maze.number[node] = len(maze.events)
        q_left = list(q); q_left[axis] = wall
        p_right = list(p); p_right[axis] = wall + 1
        node.left = divide(p, tuple(q_left), depth + 1)
        node.right = divide(tuple(p_right), q, depth + 1)
        return node

    maze.root = divide((0, 0), (width - 1, height - 1), 0)
    return maze


def astar_trace(maze, start, exit_cell):
    """Algorithm 3 of the report, recording the order in which cells are settled.
    Returns (settled, route): settled is a list of (cell, g, h) in order."""
    def h(c):
        return abs(c[0] - exit_cell[0]) + abs(c[1] - exit_cell[1])
    g = {start: 0}
    parent = {}
    settled = []
    done = set()
    queue = [(h(start), 0, start)]
    counter = 1
    while queue:
        _, _, u = heapq.heappop(queue)
        if u in done:
            continue
        done.add(u)
        settled.append((u, g[u], h(u)))
        if u == exit_cell:
            break
        for v in maze.neighbours(u):
            if g[u] + 1 < g.get(v, float("inf")):
                g[v] = g[u] + 1
                parent[v] = u
                heapq.heappush(queue, (g[v] + h(v), counter, v))
                counter += 1
    route = [exit_cell]
    while route[-1] != start:
        route.append(parent[route[-1]])
    return settled, route[::-1]


def tree_trace(maze, start, exit_cell):
    """Algorithm 2 of the report, Route, recording what it looks at.

    Events, in order: ("enter", node, a, b) when a node is entered by the descent
    looking for the route from a to b; ("discard", node) when a whole half is
    skipped because both endpoints lie in the other one; ("door", node) when a
    division's door is put on the route; ("corridor", node, cells) when a leaf
    returns a straight run. Returns (events, route)."""
    events = []

    def side(node, c):
        return "left" if node.left.contains(c) else "right"

    def corridor_run(a, b):
        (x0, y0), (x1, y1) = a, b
        step = lambda u, v: 1 if v >= u else -1
        if y0 == y1:
            return [(x, y0) for x in range(x0, x1 + step(x0, x1), step(x0, x1))]
        return [(x0, y) for y in range(y0, y1 + step(y0, y1), step(y0, y1))]

    def route(node, a, b):
        events.append(("enter", node, a, b))
        while not node.is_leaf and side(node, a) == side(node, b):
            kept = node.left if side(node, a) == "left" else node.right
            events.append(("discard", node.right if kept is node.left else node.left))
            node = kept
            events.append(("enter", node, a, b))
        if node.is_leaf:
            cells = corridor_run(a, b)
            events.append(("corridor", node, cells))
            return cells
        u, v = node.door_cells()
        events.append(("door", node))
        if side(node, a) == "left":
            return route(node.left, a, u) + route(node.right, v, b)
        return route(node.right, a, v) + route(node.left, u, b)

    return events, route(maze.root, start, exit_cell)


def is_spanning_tree(maze):
    """The invariant of Proposition 1: n - 1 doors and every cell reachable."""
    n = maze.width * maze.height
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        for v in maze.neighbours(stack.pop()):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(maze.doors) == n - 1 and len(seen) == n
