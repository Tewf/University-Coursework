#ifndef REGION_TREE_HPP
#define REGION_TREE_HPP

#include <cstddef>
#include <memory>
#include <utility>

#include "cell.hpp"

// The second of the two structures generation returns: the maze as a binary
// tree.
//
// Each division of a region creates one node, which records where its wall
// went and where its single door was left, and whose two children are the two
// sub-mazes the division created. A leaf is a corridor -- a region one cell
// thick -- which admits exactly one spanning tree and so was laid down whole.
//
// Every cell therefore has an address: the sequence of turns from the root to
// the leaf whose region contains it.
struct RegionNode {
    RegionNode(Cell upper_left, Cell lower_right, RegionNode *parent = nullptr)
        : upper_left(upper_left), lower_right(lower_right), parent(parent) {}

    Cell upper_left;
    Cell lower_right;

    // Internal nodes only. axis is the axis the wall cut (0 for x, 1 for y),
    // wall the boundary it sat on, door the place on the other axis where its
    // single door was left. axis is -1 on a leaf.
    int axis = -1;
    int wall = 0;
    int door = 0;

    std::unique_ptr<RegionNode> left;
    std::unique_ptr<RegionNode> right;
    RegionNode *parent = nullptr;  // not owning

    bool is_leaf() const { return left == nullptr; }

    // True when c lies inside the node's rectangle. This is the whole of the
    // address test: it reads no cell of the maze.
    bool holds(Cell c) const {
        return c.x >= upper_left.x && c.x <= lower_right.x &&
               c.y >= upper_left.y && c.y <= lower_right.y;
    }

    // The two cells the node's door joins, the first in its left child.
    // Requires an internal node.
    std::pair<Cell, Cell> door_cells() const {
        return {Cell::at(axis, wall, door), Cell::at(axis, wall + 1, door)};
    }

    // Number of leaves, which is the number of corridors the generator stopped
    // at. A tree with L leaves has L-1 internal nodes, one per division.
    std::size_t leaf_count() const;

    // Longest root-to-leaf path, counting edges: the depth of the recursion
    // that built the maze, and so the stack it needed.
    std::size_t depth() const;

    // The leaf whose region contains c, found by descending from this node.
    // Returns nullptr if this node does not contain c at all.
    const RegionNode *leaf_holding(Cell c) const;
};

#endif  // REGION_TREE_HPP
