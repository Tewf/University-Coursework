#ifndef SOLVER_HPP
#define SOLVER_HPP

#include <cstddef>
#include <string_view>
#include <vector>

#include "cell.hpp"
#include "maze.hpp"
#include "region_tree.hpp"

// Which distance to the exit the graph search consults.
enum class Heuristic {
    None,       // no estimate: cost so far is the only guide
    Manhattan,  // |dx| + |dy|, the steps needed on an empty grid
    Euclidean,  // straight-line distance
};

// How much weight that estimate is given. TieBreak orders cells reached at
// equal cost and changes no computed distance; Priority adds it to the cost,
// which is A*.
enum class HeuristicUse { TieBreak, Priority };

std::string_view heuristic_name(Heuristic heuristic);
std::string_view guide_name(HeuristicUse use);

// A route, and what it cost to find.
//
// Every solver here returns the same cells -- the maze is a spanning tree, so
// there is only one route -- so `examined` is what separates them: cells
// settled by the graph search, or tree nodes visited by the tree search.
struct Route {
    std::vector<Cell> cells;  // front() is the start, back() the exit; empty
                              // when the exit was not reached
    std::size_t examined = 0;

    // Doors crossed, one fewer than the cells on the route.
    std::size_t steps() const { return cells.empty() ? 0 : cells.size() - 1; }
};

// Dijkstra's algorithm over the maze graph, every door counting as one step.
//
// With Heuristic::None this is Dijkstra unadorned. Both estimates are
// admissible on this graph, so the route returned is a shortest one under
// every setting. Returns an empty route if either cell is outside the grid.
Route solve_on_graph(const Maze &maze, Cell start, Cell exit,
                     Heuristic heuristic, HeuristicUse use);

// How a run of the tree search branched. At each division either both
// endpoints fell on one side, and half the region was discarded in one step,
// or they were separated and both halves had to be entered. The ratio decides
// the cost: the recurrence is T(m) = (1 + two_way/(one_way+two_way)) T(m/2).
struct TreeBranching {
    std::size_t one_way = 0;
    std::size_t two_way = 0;
};

// The same route, read off the binary tree instead.
//
// A division's door lies on the route exactly when that division separates the
// two endpoints, and that is decided by comparing coordinates against a
// rectangle -- so the maze graph is never consulted. branching may be null.
// Returns an empty route if either cell lies outside the tree's region.
Route solve_on_tree(const RegionNode &root, Cell start, Cell exit,
                    TreeBranching *branching = nullptr);

#endif  // SOLVER_HPP
