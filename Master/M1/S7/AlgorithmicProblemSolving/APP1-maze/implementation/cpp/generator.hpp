#ifndef GENERATOR_HPP
#define GENERATOR_HPP

#include <cstdint>
#include <memory>

#include "maze.hpp"
#include "region_tree.hpp"

// What one generation produced. The two fields are the same maze seen twice:
// the graph a cell-by-cell search walks, and the binary tree that records how
// it was built. Neither is derived from the other -- the generator fills both
// as it goes, at no extra asymptotic cost.
struct Labyrinth {
    Maze graph;
    std::unique_ptr<RegionNode> tree;
};

// Builds a random maze on width x height cells by recursive division.
//
// A region thicker than one cell in both directions is cut by a full wall
// across a randomly chosen axis; the wall carries a single door, and the two
// halves are divided the same way. A region one cell thick is a corridor: it
// admits exactly one spanning tree, so it is laid down end to end and the
// recursion stops.
//
// The graph returned is a spanning tree of the grid. seed makes a run
// reproducible, and gives the same maze as the C and Python versions. Throws
// std::invalid_argument if either dimension is below 1.
Labyrinth generate_labyrinth(int width, int height, std::uint64_t seed);

#endif  // GENERATOR_HPP
