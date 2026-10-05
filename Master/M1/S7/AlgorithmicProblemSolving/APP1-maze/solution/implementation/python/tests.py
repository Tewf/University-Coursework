"""What the report claims about the two outputs, checked on real runs. The same
checks as the C version's tests.c, in the same order, so the two tallies must
agree; plain assertions, so the suite needs nothing but Python.

usage: python tests.py
"""

from __future__ import annotations

import sys

from cell import Cell
from generator import generate_labyrinth
from invariants import is_spanning_tree, max_doors_per_cell
from maze import Maze
from solver import Heuristic, HeuristicUse, solve_on_graph, solve_on_tree

checks = 0
failures = 0


def check(condition: bool, what: str) -> None:
    global checks, failures
    checks += 1
    if not condition:
        failures += 1
        print(f"  FAIL  {what}")


# Sizes that exercise the corridor base case as well as the ordinary one.
SIZES = [(1, 1), (1, 2), (2, 1), (1, 40), (40, 1),
         (2, 2), (3, 7), (8, 5), (16, 16), (31, 17)]


def generation_refuses_empty_dimensions() -> None:
    for width, height, what in [(0, 5, "a zero width is refused"),
                                (5, 0, "a zero height is refused")]:
        try:
            generate_labyrinth(width, height, 1)
            refused = False
        except ValueError:
            refused = True
        check(refused, what)


def generation_produces_a_spanning_tree() -> None:
    for width, height in SIZES:
        for seed in range(20):
            l = generate_labyrinth(width, height, seed)
            check(l.tree is not None, "generation succeeded")
            check(l.graph.door_count() + 1 == l.graph.cell_count,
                  "door count is one fewer than the cell count")
            check(is_spanning_tree(l.graph), "the maze is a spanning tree")
            check(max_doors_per_cell(l.graph) <= 4, "no cell exceeds four doors")


def a_corridor_is_laid_down_whole() -> None:
    l = generate_labyrinth(1, 40, 7)
    check(l.tree.leaf_count() == 1, "a 1x40 area is one corridor")
    check(l.tree.is_leaf(), "its region tree is a single leaf")
    check(l.graph.door_count() == 39, "it holds 39 doors")


def the_same_seed_gives_the_same_maze() -> None:
    first = generate_labyrinth(12, 9, 4242)
    second = generate_labyrinth(12, 9, 4242)
    identical = all(first.graph.has_door(Cell(x, y), Cell(x + 1, y))
                    == second.graph.has_door(Cell(x, y), Cell(x + 1, y))
                    for y in range(9) for x in range(12))
    check(identical, "two runs of one seed agree")


def the_maze_refuses_doors_that_are_not_doors() -> None:
    maze = Maze(4, 4)
    check(not maze.open_door(Cell(0, 0), Cell(2, 0)), "cells that do not touch are refused")
    check(not maze.open_door(Cell(0, 0), Cell(4, 0)), "a cell outside is refused")
    check(maze.open_door(Cell(0, 0), Cell(1, 0)), "an adjacent pair is accepted")
    check(not maze.open_door(Cell(0, 0), Cell(1, 0)), "the same door twice is refused")
    check(not maze.open_door(Cell(1, 0), Cell(0, 0)), "and refused from the other end")


def both_outputs_agree_on_the_route() -> None:
    for width, height in SIZES:
        for seed in range(10):
            l = generate_labyrinth(width, height, seed)
            start, exit_cell = Cell(0, 0), Cell(width - 1, height - 1)
            graph_route = solve_on_graph(l.graph, start, exit_cell, Heuristic.NONE,
                                         HeuristicUse.TIE_BREAK)
            tree_route = solve_on_tree(l.tree, start, exit_cell)
            check(len(graph_route.cells) > 0, "the graph search found a route")
            check(len(graph_route.cells) == len(tree_route.cells),
                  "both outputs return routes of the same length")
            if len(graph_route.cells) == len(tree_route.cells):
                check(graph_route.cells == tree_route.cells,
                      "both outputs return the same cells, in order")


def every_guide_returns_the_same_route() -> None:
    l = generate_labyrinth(20, 14, 11)
    start, exit_cell = Cell(0, 0), Cell(19, 13)
    plain = solve_on_graph(l.graph, start, exit_cell, Heuristic.NONE, HeuristicUse.TIE_BREAK)
    for heuristic in (Heuristic.MANHATTAN, Heuristic.EUCLIDEAN):
        for use in (HeuristicUse.TIE_BREAK, HeuristicUse.PRIORITY):
            guided = solve_on_graph(l.graph, start, exit_cell, heuristic, use)
            check(len(guided.cells) == len(plain.cells),
                  "a guided search returns the same route length")


def the_route_is_walkable() -> None:
    l = generate_labyrinth(20, 14, 11)
    start, exit_cell = Cell(0, 0), Cell(19, 13)
    route = solve_on_tree(l.tree, start, exit_cell).cells
    check(len(route) > 0, "the tree search found a route")
    check(all(l.graph.has_door(a, b) for a, b in zip(route, route[1:])),
          "every step of it crosses a door")
    check(route[0] == start, "it starts at the start")
    check(route[-1] == exit_cell, "it ends at the exit")


def cells_outside_the_grid_are_refused() -> None:
    l = generate_labyrinth(5, 5, 1)
    a = solve_on_graph(l.graph, Cell(5, 5), Cell(0, 0), Heuristic.NONE, HeuristicUse.TIE_BREAK)
    b = solve_on_tree(l.tree, Cell(0, 0), Cell(5, 5))
    check(not a.cells, "the graph search refuses a cell outside")
    check(not b.cells, "the tree search refuses a cell outside")


def main() -> int:
    generation_refuses_empty_dimensions()
    generation_produces_a_spanning_tree()
    a_corridor_is_laid_down_whole()
    the_same_seed_gives_the_same_maze()
    the_maze_refuses_doors_that_are_not_doors()
    both_outputs_agree_on_the_route()
    every_guide_returns_the_same_route()
    the_route_is_walkable()
    cells_outside_the_grid_are_refused()
    print(f"{checks} checks, {failures} failed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
