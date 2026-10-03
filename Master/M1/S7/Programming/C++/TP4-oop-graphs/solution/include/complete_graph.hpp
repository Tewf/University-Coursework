#pragma once

#include <cstddef>
#include <vector>

#include "graph.hpp"

// A complete graph: an edge from every vertex to every other vertex, and no
// edge from a vertex to itself. Its edges follow from size() alone, so this
// class answers the edge questions once for all complete graphs and marks
// them `final`: a derived class can no longer override them, so no complete
// graph can lose an edge. size() is left to the derived class.
//
// The inheritance is `virtual` for the same reason as in weighted_graph.hpp.
class CompleteGraph : virtual public Graph {
public:
    // size() * (size() - 1): every ordered pair of distinct vertices.
    size_t nb_edges() const final;

    // True when i != j. Throws std::invalid_argument if i or j is not a vertex.
    bool edge_exists(size_t i, size_t j) const final;

    // Every vertex but i, in increasing order.
    // Throws std::invalid_argument if i is not a vertex.
    std::vector<size_t> get_neighbors(size_t i) const final;
};
