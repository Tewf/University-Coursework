"""A maximum flow by Edmonds-Karp, with the cut that certifies it.

`FlowNetwork` holds a directed graph with integer capacities, on nodes named
by any hashable value. `max_flow` pushes along shortest augmenting paths
(Edmonds and Karp, 1972; Erickson, *Algorithms*, §10.6), so the number of
augmentations is O(VE) whatever the capacities, which matters here since a
flow value can reach a million. `source_side` reads the minimum cut off the
final residual graph (Erickson §10.3: the nodes still reachable from s).
"""

from collections import deque

INFINITY = float("inf")


class FlowNetwork:
    """A directed graph with capacities; `max_flow` leaves the flow in place.

    Each edge u -> v is stored as a pair of residual arcs, u -> v with the
    capacity and v -> u with 0, so that pushing back along a used edge needs
    no special case. Two edges u -> v add their capacities.
    """

    def __init__(self) -> None:
        self.capacity: dict[tuple, int | float] = {}
        self.flow: dict[tuple, int | float] = {}
        self.neighbours: dict = {}

    def add_edge(self, u, v, capacity) -> None:
        """Add u -> v with `capacity` (an integer, or INFINITY); creates both nodes."""
        for a, b in ((u, v), (v, u)):
            self.neighbours.setdefault(a, [])
            if b not in self.neighbours[a]:
                self.neighbours[a].append(b)
            self.capacity.setdefault((a, b), 0)
            self.flow.setdefault((a, b), 0)
        self.capacity[(u, v)] += capacity

    def residual(self, u, v):
        """How much more can be pushed from u to v: unused capacity plus flow to cancel."""
        return self.capacity[(u, v)] - self.flow[(u, v)]

    def shortest_augmenting_path(self, source, target) -> list | None:
        """A path of positive residual arcs from source to target with the fewest arcs, or None."""
        parent = {source: None}
        queue = deque([source])
        while queue:
            u = queue.popleft()
            for v in self.neighbours[u]:
                if v not in parent and self.residual(u, v) > 0:
                    parent[v] = u
                    if v == target:
                        path, node = [], target
                        while node is not None:
                            path.append(node)
                            node = parent[node]
                        return path[::-1]
                    queue.append(v)
        return None

    def push(self, path, amount) -> None:
        """Add `amount` of flow along `path`, cancelling flow where the arc is a reverse one."""
        for u, v in zip(path, path[1:]):
            self.flow[(u, v)] += amount
            self.flow[(v, u)] -= amount

    def max_flow(self, source, target, trace: list | None = None):
        """Return the value of a maximum flow from source to target; the flow stays in `self.flow`.

        With `trace` a list, every augmentation appends (path, bottleneck) to it,
        in order, so a reader can replay the run frame by frame. Capacities must
        be integers or INFINITY, and some finite cut must separate the two nodes.
        """
        value = 0
        while (path := self.shortest_augmenting_path(source, target)) is not None:
            bottleneck = min(self.residual(u, v) for u, v in zip(path, path[1:]))
            self.push(path, bottleneck)
            value += bottleneck
            if trace is not None:
                trace.append((path, bottleneck))
        return value

    def source_side(self, source) -> set:
        """The nodes reachable from `source` in the residual graph: the S side of a minimum cut once `max_flow` has run."""
        seen, stack = {source}, [source]
        while stack:
            u = stack.pop()
            for v in self.neighbours[u]:
                if v not in seen and self.residual(u, v) > 0:
                    seen.add(v)
                    stack.append(v)
        return seen

    def cut_capacity(self, side: set):
        """The total capacity of the edges leaving `side`, the capacity of the cut (side, rest)."""
        return sum(capacity for (u, v), capacity in self.capacity.items() if u in side and v not in side)
