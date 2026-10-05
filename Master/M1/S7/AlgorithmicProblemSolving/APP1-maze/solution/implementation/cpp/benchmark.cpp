// Measures what each way of solving the maze costs, over many mazes and seeds.
// Same sizes, seeds and table as the C version, which produced the report's
// numbers; pass a seed count to change the sample.

#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <string>

#include "generator.hpp"
#include "invariants.hpp"
#include "solver.hpp"

namespace {

struct Totals {
    double steps = 0, dijkstra = 0, tie_manhattan = 0, tie_euclidean = 0;
    double star_manhattan = 0, star_euclidean = 0, tree_nodes = 0;
    double leaves = 0, depth = 0, one_way = 0, two_way = 0;
};

double examined(const Maze &maze, Cell start, Cell exit_cell,
                Heuristic heuristic, HeuristicUse use, double *steps = nullptr) {
    const Route route = solve_on_graph(maze, start, exit_cell, heuristic, use);
    if (steps != nullptr) {
        *steps = static_cast<double>(route.steps());
    }
    return static_cast<double>(route.examined);
}

}  // namespace

int main(int argc, char **argv) {
    static constexpr int sizes[] = {16, 32, 64, 128, 256};  // square mazes
    unsigned long seeds = 200;
    std::size_t checked = 0;

    if (argc > 1) {
        seeds = std::strtoul(argv[1], nullptr, 10);
        if (seeds == 0) {
            std::fprintf(stderr, "usage: %s [seeds per size]\n", argv[0]);
            return EXIT_FAILURE;
        }
    }

    std::printf("%lu mazes per size, start (0,0), exit at the far corner\n\n", seeds);
    std::printf("%-10s%8s%8s   %-28s   %-18s%10s\n", "", "", "",
                "graph output: cells examined", "", "tree output");
    std::printf("%-10s%8s%8s%9s%9s%9s%9s%9s%11s\n", "size", "cells", "steps",
                "dijkstra", "tie:man", "tie:euc", "A*:man", "A*:euc", "nodes");

    for (const int side : sizes) {
        Totals total;
        const Cell start{0, 0};
        const Cell exit_cell{side - 1, side - 1};

        for (unsigned long seed = 0; seed < seeds; ++seed) {
            const Labyrinth l = generate_labyrinth(side, side, seed);
            double steps = 0.0;

            total.dijkstra += examined(l.graph, start, exit_cell, Heuristic::None,
                                       HeuristicUse::TieBreak, &steps);
            total.steps += steps;
            total.tie_manhattan += examined(l.graph, start, exit_cell,
                                            Heuristic::Manhattan, HeuristicUse::TieBreak);
            total.tie_euclidean += examined(l.graph, start, exit_cell,
                                            Heuristic::Euclidean, HeuristicUse::TieBreak);
            total.star_manhattan += examined(l.graph, start, exit_cell,
                                             Heuristic::Manhattan, HeuristicUse::Priority);
            total.star_euclidean += examined(l.graph, start, exit_cell,
                                             Heuristic::Euclidean, HeuristicUse::Priority);

            TreeBranching branching;
            const Route on_tree = solve_on_tree(*l.tree, start, exit_cell, &branching);
            total.tree_nodes += static_cast<double>(on_tree.examined);
            total.one_way += static_cast<double>(branching.one_way);
            total.two_way += static_cast<double>(branching.two_way);
            total.leaves += static_cast<double>(l.tree->leaf_count());
            total.depth += static_cast<double>(l.tree->depth());

            // A generator that checked its own work would only confirm its own
            // assumptions, so the invariant is verified out here.
            if (!is_spanning_tree(l.graph)) {
                std::fprintf(stderr, "not a spanning tree: %dx%d seed %lu\n",
                             side, side, seed);
                return EXIT_FAILURE;
            }
            ++checked;
        }

        const double n = static_cast<double>(seeds);
        const std::string label = std::to_string(side) + "x" + std::to_string(side);
        std::printf("%-10s%8d%8.0f%9.0f%9.0f%9.0f%9.0f%9.0f%11.0f\n",
                    label.c_str(), side * side, total.steps / n, total.dijkstra / n,
                    total.tie_manhattan / n, total.tie_euclidean / n,
                    total.star_manhattan / n, total.star_euclidean / n,
                    total.tree_nodes / n);

        const double one = total.one_way / n;
        const double two = total.two_way / n;
        const double p = one + two > 0.0 ? two / (one + two) : 0.0;
        const double nodes = total.tree_nodes / n;
        std::fprintf(stderr,
                     "  %dx%d  leaves %.0f  depth %.1f  one-way %.0f  two-way %.0f"
                     "  p %.2f  log2(1+p) %.2f  fitted %.2f\n",
                     side, side, total.leaves / n, total.depth / n, one, two, p,
                     std::log2(1.0 + p),
                     std::log(nodes) / std::log(static_cast<double>(side * side)));
    }

    std::printf("\n%zu mazes checked: every one a spanning tree\n", checked);
    return EXIT_SUCCESS;
}
