"""Prim's algorithm on a board: the minimum spanning tree of the complete graph of the holes, as parent pointers.

The graph is complete, with the distance between holes as the edge weight, so the array version of
Prim is the right one: one scan of the keys per added hole, n^2 steps in all, where the heap version
of CLRS (section 23.2) would cost n^2 log n on n^2 edges. The order the holes join the tree is the
greedy choice the cut property proves safe (CLRS, Theorem 23.1): report, section 4.
"""
import math

from board import Board, distance

Parent = list[int | None]


def prim(board: Board, root: int = 0) -> Parent:
    """Minimum spanning tree of `board` grown from `root`, as a parent list: parent[v] is the hole v hangs from, None for the root.

    Every hole must be distinct from the root in index, not in position: two holes at the same
    point are joined by an edge of weight 0. `board` must hold at least one hole.
    """
    count = len(board)
    key = [math.inf] * count            # the lightest known edge from v to the tree
    parent: Parent = [None] * count     # its other end
    in_tree = [False] * count
    key[root] = 0.0
    for _ in range(count):
        nearest = min((v for v in range(count) if not in_tree[v]), key=lambda v: key[v])
        in_tree[nearest] = True
        for v in range(count):
            if not in_tree[v]:
                weight = distance(board[nearest], board[v])
                if weight < key[v]:
                    key[v], parent[v] = weight, nearest
    return parent


def tree_edges(parent: Parent) -> list[tuple[int, int]]:
    """The edges (parent[v], v) of the tree, one per hole but the root."""
    return [(p, v) for v, p in enumerate(parent) if p is not None]


def tree_weight(board: Board, parent: Parent) -> float:
    """Total length of the tree's edges: the lower bound on the shortest tour (report, Lemma 1)."""
    return sum(distance(board[u], board[v]) for u, v in tree_edges(parent))


def adjacency(count: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Neighbour lists of the `count` holes under `edges`, in the order the edges are given; an edge given twice appears twice."""
    neighbours: list[list[int]] = [[] for _ in range(count)]
    for u, v in edges:
        neighbours[u].append(v)
        neighbours[v].append(u)
    return neighbours
