// What the report claims about the two outputs, checked on real runs. The same
// checks as the C version's tests.c, in the same order, so the two tallies
// must agree; plain assertions, so the suite needs nothing but a compiler.

#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <utility>

#include "generator.hpp"
#include "invariants.hpp"
#include "solver.hpp"

namespace {

int checks = 0;
int failures = 0;

void check(bool condition, const char *what) {
    ++checks;
    if (!condition) {
        ++failures;
        std::printf("  FAIL  %s\n", what);
    }
}

// Sizes that exercise the corridor base case as well as the ordinary one.
constexpr int sizes[][2] = {{1, 1}, {1, 2}, {2, 1}, {1, 40}, {40, 1},
                            {2, 2}, {3, 7}, {8, 5}, {16, 16}, {31, 17}};

void generation_refuses_empty_dimensions() {
    for (const auto &[width, height] : {std::pair{0, 5}, std::pair{5, 0}}) {
        bool refused = false;
        try {
            generate_labyrinth(width, height, 1);
        } catch (const std::invalid_argument &) {
            refused = true;
        }
        check(refused, width == 0 ? "a zero width is refused" : "a zero height is refused");
    }
}

void generation_produces_a_spanning_tree() {
    for (const auto &size : sizes) {
        for (unsigned long seed = 0; seed < 20; ++seed) {
            const Labyrinth l = generate_labyrinth(size[0], size[1], seed);
            check(l.tree != nullptr, "generation succeeded");
            check(l.graph.door_count() + 1 == l.graph.cell_count(),
                  "door count is one fewer than the cell count");
            check(is_spanning_tree(l.graph), "the maze is a spanning tree");
            check(max_doors_per_cell(l.graph) <= 4, "no cell exceeds four doors");
        }
    }
}

void a_corridor_is_laid_down_whole() {
    const Labyrinth l = generate_labyrinth(1, 40, 7);
    check(l.tree->leaf_count() == 1, "a 1x40 area is one corridor");
    check(l.tree->is_leaf(), "its region tree is a single leaf");
    check(l.graph.door_count() == 39, "it holds 39 doors");
}

void the_same_seed_gives_the_same_maze() {
    const Labyrinth first = generate_labyrinth(12, 9, 4242);
    const Labyrinth second = generate_labyrinth(12, 9, 4242);
    bool identical = true;
    for (int y = 0; y < 9; ++y) {
        for (int x = 0; x < 12; ++x) {
            if (first.graph.has_door({x, y}, {x + 1, y}) !=
                second.graph.has_door({x, y}, {x + 1, y})) {
                identical = false;
            }
        }
    }
    check(identical, "two runs of one seed agree");
}

void the_maze_refuses_doors_that_are_not_doors() {
    Maze maze(4, 4);
    check(!maze.open_door({0, 0}, {2, 0}), "cells that do not touch are refused");
    check(!maze.open_door({0, 0}, {4, 0}), "a cell outside is refused");
    check(maze.open_door({0, 0}, {1, 0}), "an adjacent pair is accepted");
    check(!maze.open_door({0, 0}, {1, 0}), "the same door twice is refused");
    check(!maze.open_door({1, 0}, {0, 0}), "and refused from the other end");
}

void both_outputs_agree_on_the_route() {
    for (const auto &size : sizes) {
        for (unsigned long seed = 0; seed < 10; ++seed) {
            const Labyrinth l = generate_labyrinth(size[0], size[1], seed);
            const Cell start{0, 0};
            const Cell exit_cell{size[0] - 1, size[1] - 1};
            const Route graph_route = solve_on_graph(l.graph, start, exit_cell,
                                                     Heuristic::None, HeuristicUse::TieBreak);
            const Route tree_route = solve_on_tree(*l.tree, start, exit_cell);

            check(!graph_route.cells.empty(), "the graph search found a route");
            check(graph_route.cells.size() == tree_route.cells.size(),
                  "both outputs return routes of the same length");
            if (graph_route.cells.size() == tree_route.cells.size()) {
                check(graph_route.cells == tree_route.cells,
                      "both outputs return the same cells, in order");
            }
        }
    }
}

void every_guide_returns_the_same_route() {
    const Labyrinth l = generate_labyrinth(20, 14, 11);
    const Cell start{0, 0};
    const Cell exit_cell{19, 13};
    const Route plain = solve_on_graph(l.graph, start, exit_cell, Heuristic::None,
                                       HeuristicUse::TieBreak);
    for (const Heuristic heuristic : {Heuristic::Manhattan, Heuristic::Euclidean}) {
        for (const HeuristicUse use : {HeuristicUse::TieBreak, HeuristicUse::Priority}) {
            const Route guided = solve_on_graph(l.graph, start, exit_cell, heuristic, use);
            check(guided.cells.size() == plain.cells.size(),
                  "a guided search returns the same route length");
        }
    }
}

void the_route_is_walkable() {
    const Labyrinth l = generate_labyrinth(20, 14, 11);
    const Cell start{0, 0};
    const Cell exit_cell{19, 13};
    const Route route = solve_on_tree(*l.tree, start, exit_cell);
    bool walkable = true;
    for (std::size_t i = 1; i < route.cells.size(); ++i) {
        if (!l.graph.has_door(route.cells[i - 1], route.cells[i])) {
            walkable = false;
        }
    }
    check(!route.cells.empty(), "the tree search found a route");
    check(walkable, "every step of it crosses a door");
    check(route.cells.front() == start, "it starts at the start");
    check(route.cells.back() == exit_cell, "it ends at the exit");
}

void cells_outside_the_grid_are_refused() {
    const Labyrinth l = generate_labyrinth(5, 5, 1);
    const Route a = solve_on_graph(l.graph, {5, 5}, {0, 0}, Heuristic::None,
                                   HeuristicUse::TieBreak);
    const Route b = solve_on_tree(*l.tree, {0, 0}, {5, 5});
    check(a.cells.empty(), "the graph search refuses a cell outside");
    check(b.cells.empty(), "the tree search refuses a cell outside");
}

}  // namespace

int main() {
    generation_refuses_empty_dimensions();
    generation_produces_a_spanning_tree();
    a_corridor_is_laid_down_whole();
    the_same_seed_gives_the_same_maze();
    the_maze_refuses_doors_that_are_not_doors();
    both_outputs_agree_on_the_route();
    every_guide_returns_the_same_route();
    the_route_is_walkable();
    cells_outside_the_grid_are_refused();

    std::printf("%d checks, %d failed\n", checks, failures);
    return failures == 0 ? EXIT_SUCCESS : EXIT_FAILURE;
}
