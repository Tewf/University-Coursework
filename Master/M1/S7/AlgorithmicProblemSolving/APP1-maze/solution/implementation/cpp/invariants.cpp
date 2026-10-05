#include "invariants.hpp"

#include <vector>

bool is_connected(const Maze &maze) {
    std::vector<bool> seen(maze.cell_count(), false);
    std::vector<Cell> stack{{0, 0}};
    std::size_t reached = 1;

    seen[maze.index({0, 0})] = true;
    while (!stack.empty()) {
        const Cell here = stack.back();
        stack.pop_back();
        for (const Cell next : maze.neighbours(here)) {
            const std::size_t index = maze.index(next);
            if (seen[index]) {
                continue;
            }
            seen[index] = true;
            ++reached;
            stack.push_back(next);
        }
    }
    return reached == maze.cell_count();
}

bool is_spanning_tree(const Maze &maze) {
    return maze.door_count() + 1 == maze.cell_count() && is_connected(maze);
}

std::size_t max_doors_per_cell(const Maze &maze) {
    std::size_t most = 0;
    for (int y = 0; y < maze.height(); ++y) {
        for (int x = 0; x < maze.width(); ++x) {
            const std::size_t count = maze.neighbours({x, y}).size();
            most = count > most ? count : most;
        }
    }
    return most;
}
