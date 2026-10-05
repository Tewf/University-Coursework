"""Measures what each way of solving the maze costs, over many mazes and seeds.
Same sizes, seeds and table as the C version, which produced the report's
numbers. Python is about forty-five times slower, so the default sample is 20 seeds
per size rather than 200; pass a count to change it.

usage: python benchmark.py [seeds per size]
"""

from __future__ import annotations

import math
import sys

from cell import Cell
from generator import generate_labyrinth
from invariants import is_spanning_tree
from solver import Heuristic, HeuristicUse, TreeBranching, solve_on_graph, solve_on_tree

SIDES = (16, 32, 64, 128, 256)  # square mazes
COLUMNS = ("steps", "dijkstra", "tie_manhattan", "tie_euclidean",
           "star_manhattan", "star_euclidean", "tree_nodes")
GUIDED = {"tie_manhattan": (Heuristic.MANHATTAN, HeuristicUse.TIE_BREAK),
          "tie_euclidean": (Heuristic.EUCLIDEAN, HeuristicUse.TIE_BREAK),
          "star_manhattan": (Heuristic.MANHATTAN, HeuristicUse.PRIORITY),
          "star_euclidean": (Heuristic.EUCLIDEAN, HeuristicUse.PRIORITY)}


def main(argv: list[str]) -> int:
    try:
        seeds = int(argv[1]) if len(argv) > 1 else 20
    except ValueError:
        seeds = 0
    if seeds <= 0:
        print(f"usage: {argv[0]} [seeds per size]", file=sys.stderr)
        return 1

    print(f"{seeds} mazes per size, start (0,0), exit at the far corner\n")
    print("%-10s%8s%8s   %-28s   %-18s%10s" % ("", "", "", "graph output: cells examined",
                                               "", "tree output"))
    print("%-10s%8s%8s%9s%9s%9s%9s%9s%11s" % ("size", "cells", "steps", "dijkstra",
                                             "tie:man", "tie:euc", "A*:man", "A*:euc",
                                             "nodes"))
    checked = 0
    for side in SIDES:
        total = dict.fromkeys(COLUMNS + ("leaves", "depth", "one_way", "two_way"), 0.0)
        start, exit_cell = Cell(0, 0), Cell(side - 1, side - 1)
        for seed in range(seeds):
            l = generate_labyrinth(side, side, seed)
            plain = solve_on_graph(l.graph, start, exit_cell, Heuristic.NONE,
                                   HeuristicUse.TIE_BREAK)
            total["steps"] += plain.steps
            total["dijkstra"] += plain.examined
            for column, (heuristic, use) in GUIDED.items():
                total[column] += solve_on_graph(l.graph, start, exit_cell,
                                                heuristic, use).examined
            branching = TreeBranching()
            total["tree_nodes"] += solve_on_tree(l.tree, start, exit_cell, branching).examined
            total["one_way"] += branching.one_way
            total["two_way"] += branching.two_way
            total["leaves"] += l.tree.leaf_count()
            total["depth"] += l.tree.depth()

            # A generator that checked its own work would only confirm its own
            # assumptions, so the invariant is verified out here.
            if not is_spanning_tree(l.graph):
                print(f"not a spanning tree: {side}x{side} seed {seed}", file=sys.stderr)
                return 1
            checked += 1

        mean = {key: value / seeds for key, value in total.items()}
        print("%-10s%8d" % (f"{side}x{side}", side * side)
              + "%8.0f%9.0f%9.0f%9.0f%9.0f%9.0f%11.0f" % tuple(mean[c] for c in COLUMNS))
        one, two = mean["one_way"], mean["two_way"]
        p = two / (one + two) if one + two > 0 else 0.0
        print("  %dx%d  leaves %.0f  depth %.1f  one-way %.0f  two-way %.0f"
              "  p %.2f  log2(1+p) %.2f  fitted %.2f"
              % (side, side, mean["leaves"], mean["depth"], one, two, p,
                 math.log2(1 + p), math.log(mean["tree_nodes"]) / math.log(side * side)),
              file=sys.stderr)

    print(f"\n{checked} mazes checked: every one a spanning tree")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
