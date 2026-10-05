#ifndef MAZE_HPP
#define MAZE_HPP

#include <array>
#include <cstddef>
#include <span>
#include <vector>

#include "cell.hpp"

// The first of the two structures generation returns: the maze as a graph.
//
// Every cell is a node holding the neighbours it has a door to. A door is
// recorded at both of its ends, and a wall is recorded nowhere -- it is simply
// a door that was never opened. A cell has four sides, so a node never holds
// more than four neighbours.
//
// Once a generator has finished the graph is a spanning tree of the grid:
// width * height - 1 doors, and exactly one simple path between any two cells.
class Maze {
public:
    // A maze of width x height cells with no doors. Throws
    // std::invalid_argument if either dimension is below 1.
    Maze(int width, int height);

    int width() const { return width_; }
    int height() const { return height_; }
    std::size_t cell_count() const { return nodes_.size(); }

    // Number of doors, each counted once.
    std::size_t door_count() const;

    // Opens a door between two adjacent cells of the maze. Returns false and
    // changes nothing if either cell is outside, if they do not share a side,
    // or if the door is already open: a generator that opens one twice has a
    // bug, and silence would hide it.
    bool open_door(Cell a, Cell b);

    // True when a door joins a and b. Safe to ask about any pair.
    bool has_door(Cell a, Cell b) const;

    // The cells c has a door to. The view stays valid until the next door is
    // opened. Requires contains(c).
    std::span<const Cell> neighbours(Cell c) const;

    // A dense index in [0, cell_count()) for c, so that an algorithm can hold
    // one entry per cell in a flat array. Requires contains(c).
    std::size_t index(Cell c) const {
        return static_cast<std::size_t>(c.y) * static_cast<std::size_t>(width_) +
               static_cast<std::size_t>(c.x);
    }

    bool contains(Cell c) const {
        return c.x >= 0 && c.x < width_ && c.y >= 0 && c.y < height_;
    }

private:
    // Four sides, so the neighbours fit in a fixed array and a node never
    // allocates.
    struct Node {
        std::array<Cell, 4> neighbour{};
        std::size_t count = 0;
    };

    int width_;
    int height_;
    std::vector<Node> nodes_;
};

#endif  // MAZE_HPP
