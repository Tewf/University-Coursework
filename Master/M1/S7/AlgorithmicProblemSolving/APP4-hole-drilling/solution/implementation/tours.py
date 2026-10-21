"""Every drilling order the report compares: the current one, the nearest-hole rule, the two tree-based approximations and the exact optimum.

Each function takes a board and returns a tour, a list of the hole indices in drilling order; the
length is `board.tour_length`. `christofides` is the only one that leaves the standard library,
for the minimum-weight perfect matching (networkx).
"""
import math
from itertools import combinations

from board import Board, Tour, distance
from spanning_tree import adjacency, prim, tree_edges, tree_weight
from walks import euler_circuit, euler_walk, shortcut


def intern_order(board: Board) -> Tour:
    """The machine's current order: the holes from the top down, and from left to right within a row."""
    return sorted(range(len(board)), key=lambda i: (board[i][1], board[i][0]))


def nearest_neighbour(board: Board, start: int = 0) -> Tour:
    """From `start`, always the nearest undrilled hole next; a tie goes to the lowest index."""
    tour, remaining = [start], set(range(len(board))) - {start}
    while remaining:
        here = board[tour[-1]]
        nearest = min(remaining, key=lambda i: (distance(here, board[i]), i))
        remaining.remove(nearest)
        tour.append(nearest)
    return tour


def mst_lower_bound(board: Board) -> float:
    """Weight of a minimum spanning tree of `board`: no tour is shorter (report, Lemma 1)."""
    return tree_weight(board, prim(board))


def double_tree(board: Board, root: int = 0) -> Tour:
    """The 2-approximation: the minimum spanning tree walked depth-first from `root`, each hole kept at its first visit."""
    neighbours = adjacency(len(board), tree_edges(prim(board, root)))
    return shortcut(euler_walk(neighbours, root))


def odd_degree_holes(neighbours: list[list[int]]) -> list[int]:
    """The holes of odd degree; there is an even number of them, since the degrees add up to twice the edge count."""
    return [v for v, adjacent in enumerate(neighbours) if len(adjacent) % 2 == 1]


def minimum_perfect_matching(board: Board, holes: list[int]) -> list[tuple[int, int]]:
    """A perfect matching of `holes` (an even-size list) of minimum total distance, as pairs of hole indices.

    Blossom-based, through networkx: `min_weight_matching` returns a minimum-weight matching among
    those of maximum cardinality, which on a complete graph of an even number of vertices is
    perfect. Importing networkx here keeps every other order free of it.
    """
    import networkx  # the m1ai environment holds it; see README

    graph = networkx.Graph()
    graph.add_nodes_from(holes)
    for u, v in combinations(holes, 2):
        graph.add_edge(u, v, weight=distance(board[u], board[v]))
    return [tuple(pair) for pair in networkx.min_weight_matching(graph, weight="weight")]


def christofides(board: Board, root: int = 0) -> Tour:
    """The 3/2-approximation: the tree plus a minimum perfect matching of its odd holes, walked as an Euler circuit from `root`, then shortcut."""
    edges = tree_edges(prim(board, root))
    tree = adjacency(len(board), edges)
    matching = minimum_perfect_matching(board, odd_degree_holes(tree))
    return shortcut(euler_circuit(adjacency(len(board), edges + matching), root))


def held_karp(board: Board) -> Tour:
    """The shortest tour, by dynamic programming over subsets (Held-Karp): n^2 2^n time, n 2^n space, so keep n at a dozen or so.

    c[S][v] is the shortest path from hole 0 through every hole of S ending at v, S a bitmask over
    holes 1..n-1; the tour closes back to 0 and is read back through the stored predecessors.
    """
    count = len(board)
    if count == 1:
        return [0]
    full = (1 << (count - 1)) - 1
    cost = [[math.inf] * count for _ in range(1 << (count - 1))]
    previous = [[-1] * count for _ in range(1 << (count - 1))]
    for v in range(1, count):
        cost[1 << (v - 1)][v] = distance(board[0], board[v])
    for subset in range(1, full + 1):
        for v in range(1, count):
            if not subset & (1 << (v - 1)) or cost[subset][v] == math.inf:
                continue
            for w in range(1, count):
                if subset & (1 << (w - 1)):
                    continue
                extended, candidate = subset | (1 << (w - 1)), cost[subset][v] + distance(board[v], board[w])
                if candidate < cost[extended][w]:
                    cost[extended][w], previous[extended][w] = candidate, v
    last = min(range(1, count), key=lambda v: cost[full][v] + distance(board[v], board[0]))
    tour, subset = [], full
    while last > 0:
        tour.append(last)
        subset, last = subset & ~(1 << (last - 1)), previous[subset][last]
    return [0] + tour[::-1]
