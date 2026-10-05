// Generates one maze, solves it on each of its two outputs, and reports what
// each cost. Every solver returns the same route -- the maze is a spanning
// tree, so there is only one -- so the figure that differs is how much of the
// maze each had to examine. Prints exactly what the C version prints.

#include <array>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <utility>

#include "generator.hpp"
#include "invariants.hpp"
#include "solver.hpp"
#include "svg.hpp"

int main(int argc, char **argv) {
    int width = 24;
    int height = 16;
    unsigned long seed = 1;
    std::string svg_path = "maze.svg";

    if (argc > 1) { width = std::atoi(argv[1]); }
    if (argc > 2) { height = std::atoi(argv[2]); }
    if (argc > 3) { seed = std::strtoul(argv[3], nullptr, 10); }
    if (argc > 4) { svg_path = argv[4]; }
    if (width < 1 || height < 1) {
        std::fprintf(stderr, "usage: %s [width] [height] [seed] [output.svg]\n", argv[0]);
        std::fprintf(stderr, "  defaults: 24 16 1 maze.svg\n");
        return EXIT_FAILURE;
    }

    const Labyrinth labyrinth = generate_labyrinth(width, height, seed);
    const Cell start{0, 0};
    const Cell exit_cell{width - 1, height - 1};

    std::printf("%dx%d, seed %lu: %zu cells, %zu doors, %zu corridors, tree depth %zu\n",
                width, height, seed, labyrinth.graph.cell_count(),
                labyrinth.graph.door_count(), labyrinth.tree->leaf_count(),
                labyrinth.tree->depth());
    std::printf("  spanning tree: %s\n",
                is_spanning_tree(labyrinth.graph) ? "yes" : "NO");

    static constexpr std::array<std::pair<Heuristic, HeuristicUse>, 5> guides{{
        {Heuristic::None, HeuristicUse::TieBreak},
        {Heuristic::Manhattan, HeuristicUse::TieBreak},
        {Heuristic::Euclidean, HeuristicUse::TieBreak},
        {Heuristic::Manhattan, HeuristicUse::Priority},
        {Heuristic::Euclidean, HeuristicUse::Priority},
    }};
    Route route;
    std::printf("  graph output, Dijkstra:\n");
    for (const auto &[heuristic, use] : guides) {
        route = solve_on_graph(labyrinth.graph, start, exit_cell, heuristic, use);
        std::printf("    %-10s as %-10s %5zu steps, %6zu cells examined\n",
                    std::string(heuristic_name(heuristic)).c_str(),
                    std::string(guide_name(use)).c_str(), route.steps(),
                    route.examined);
    }

    const Route on_tree = solve_on_tree(*labyrinth.tree, start, exit_cell);
    std::printf("  tree output, common ancestor:\n");
    std::printf("    %-24s %5zu steps, %6zu nodes examined\n", "",
                on_tree.steps(), on_tree.examined);

    if (!write_maze_svg(labyrinth.graph, svg_path, route.cells, exit_cell)) {
        std::fprintf(stderr, "error: could not write %s\n", svg_path.c_str());
        return EXIT_FAILURE;
    }
    std::printf("wrote %s\n", svg_path.c_str());
    return EXIT_SUCCESS;
}
