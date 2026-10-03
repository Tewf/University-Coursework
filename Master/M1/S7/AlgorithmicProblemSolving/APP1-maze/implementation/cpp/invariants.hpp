#ifndef INVARIANTS_HPP
#define INVARIANTS_HPP

#include <cstddef>

#include "maze.hpp"

// Checks of the properties a finished maze is required to have. They are kept
// apart from the generator on purpose: a generator that checked its own work
// would only ever confirm its own assumptions.

// True when every cell is reachable from every other.
bool is_connected(const Maze &maze);

// True when the maze is a spanning tree of the grid: connected, and carrying
// exactly one door fewer than it has cells. Those two together imply acyclic,
// so a separate cycle hunt would be redundant.
bool is_spanning_tree(const Maze &maze);

// Largest number of doors on any one cell. Can never exceed 4.
std::size_t max_doors_per_cell(const Maze &maze);

#endif  // INVARIANTS_HPP
