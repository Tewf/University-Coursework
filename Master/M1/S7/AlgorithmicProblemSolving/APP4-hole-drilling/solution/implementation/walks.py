"""Walks that use every edge of a tree or a multigraph once, and their shortcut into a tour.

A walk is a list of hole indices with repeats; shortcutting keeps the first visit of each hole.
Under the triangle inequality the shortcut is never longer than the walk (report, Lemma 2).
"""
from board import Tour


def euler_walk(neighbours: list[list[int]], root: int) -> list[int]:
    """The depth-first walk of a tree from `root`: the root, then each child's walk followed by the root again.

    Every edge is traversed twice, down and back up, so the list is an Euler tour of the tree with
    its edges doubled; it has 2 * (number of edges) + 1 entries. `neighbours` must be a tree.
    """
    walk = [root]

    def descend(vertex: int, parent: int | None) -> None:
        for child in neighbours[vertex]:
            if child != parent:
                walk.append(child)
                descend(child, vertex)
                walk.append(vertex)

    descend(root, None)
    return walk


def euler_circuit(neighbours: list[list[int]], start: int) -> list[int]:
    """A closed walk from `start` using every edge of the multigraph exactly once (Hierholzer's algorithm).

    `neighbours` must be connected with every degree even; parallel edges are allowed and are
    distinct edges. The result starts and ends at `start`, with (number of edges) + 1 entries.
    """
    remaining = [list(adjacent) for adjacent in neighbours]
    stack, circuit = [start], []
    while stack:
        vertex = stack[-1]
        if remaining[vertex]:
            other = remaining[vertex].pop()
            remaining[other].remove(vertex)
            stack.append(other)
        else:
            circuit.append(stack.pop())
    return circuit[::-1]


def shortcut(walk: list[int]) -> Tour:
    """The tour that visits the holes in order of their first appearance in `walk`."""
    seen: set[int] = set()
    tour = []
    for vertex in walk:
        if vertex not in seen:
            seen.add(vertex)
            tour.append(vertex)
    return tour
