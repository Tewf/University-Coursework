"""Generates one maze, solves it on each of its two outputs, and reports what
each cost. Every solver returns the same route -- the maze is a spanning tree,
so there is only one -- so the figure that differs is how much of the maze each
had to examine. Prints exactly what the C version prints.

usage: python main.py [width] [height] [seed] [output.svg]
"""

from __future__ import annotations

import sys

from cell import Cell
from generator import generate_labyrinth
from invariants import is_spanning_tree
from solver import Heuristic, HeuristicUse, Route, solve_on_graph, solve_on_tree
from svg import write_maze_svg

GUIDES = [(Heuristic.NONE, HeuristicUse.TIE_BREAK),
          (Heuristic.MANHATTAN, HeuristicUse.TIE_BREAK),
          (Heuristic.EUCLIDEAN, HeuristicUse.TIE_BREAK),
          (Heuristic.MANHATTAN, HeuristicUse.PRIORITY),
          (Heuristic.EUCLIDEAN, HeuristicUse.PRIORITY)]


def main(argv: list[str]) -> int:
    try:
        width = int(argv[1]) if len(argv) > 1 else 24
        height = int(argv[2]) if len(argv) > 2 else 16
        seed = int(argv[3]) if len(argv) > 3 else 1
    except ValueError:
        width = height = seed = 0
    svg_path = argv[4] if len(argv) > 4 else "maze.svg"
    if width < 1 or height < 1 or seed < 0:
        print(f"usage: {argv[0]} [width] [height] [seed] [output.svg]", file=sys.stderr)
        print("  defaults: 24 16 1 maze.svg", file=sys.stderr)
        return 1

    labyrinth = generate_labyrinth(width, height, seed)
    graph, tree = labyrinth.graph, labyrinth.tree
    start, exit_cell = Cell(0, 0), Cell(width - 1, height - 1)

    print(f"{width}x{height}, seed {seed}: {graph.cell_count} cells, "
          f"{graph.door_count()} doors, {tree.leaf_count()} corridors, "
          f"tree depth {tree.depth()}")
    print(f"  spanning tree: {'yes' if is_spanning_tree(graph) else 'NO'}")

    route = Route()
    print("  graph output, Dijkstra:")
    for heuristic, use in GUIDES:
        route = solve_on_graph(graph, start, exit_cell, heuristic, use)
        print(f"    {heuristic.value:<10} as {use.value:<10} {route.steps:5d} steps, "
              f"{route.examined:6d} cells examined")

    on_tree = solve_on_tree(tree, start, exit_cell)
    print("  tree output, common ancestor:")
    print(f"    {'':<24} {on_tree.steps:5d} steps, {on_tree.examined:6d} nodes examined")

    if not write_maze_svg(graph, svg_path, route.cells, exit_cell):
        print(f"error: could not write {svg_path}", file=sys.stderr)
        return 1
    print(f"wrote {svg_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
