#include "maze.hpp"

#include <algorithm>
#include <stdexcept>

Maze::Maze(int width, int height) : width_(width), height_(height) {
    if (width < 1 || height < 1) {
        throw std::invalid_argument("a maze needs at least one cell each way");
    }
    nodes_.resize(static_cast<std::size_t>(width) *
                  static_cast<std::size_t>(height));
}

std::size_t Maze::door_count() const {
    std::size_t ends = 0;
    for (const Node &node : nodes_) {
        ends += node.count;
    }
    return ends / 2;  // every door is recorded at both of its ends
}

bool Maze::has_door(Cell a, Cell b) const {
    if (!contains(a) || !contains(b)) {
        return false;
    }
    const auto doors = neighbours(a);
    return std::find(doors.begin(), doors.end(), b) != doors.end();
}

bool Maze::open_door(Cell a, Cell b) {
    if (!contains(a) || !contains(b) || !a.adjacent(b) || has_door(a, b)) {
        return false;
    }
    Node &from = nodes_[index(a)];
    Node &to = nodes_[index(b)];
    if (from.count >= 4 || to.count >= 4) {
        return false;  // unreachable on a grid, but the array must not overrun
    }
    from.neighbour[from.count++] = b;
    to.neighbour[to.count++] = a;
    return true;
}

std::span<const Cell> Maze::neighbours(Cell c) const {
    const Node &node = nodes_[index(c)];
    return {node.neighbour.data(), node.count};
}
