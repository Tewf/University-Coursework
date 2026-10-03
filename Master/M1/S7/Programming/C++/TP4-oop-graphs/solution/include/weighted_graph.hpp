#pragma once

#include <cstddef>
#include <vector>

#include "graph.hpp"

// A graph whose every edge carries a weight (a travel time, a distance).
// Still abstract: it adds reading a weight to the Graph interface. Setting
// weights is left to each storage, since a graph built from coordinates
// computes its weights and has none to set.
//
// The inheritance is `virtual` so that a class deriving from both
// WeightedGraph and CompleteGraph holds one Graph, not two (coordinates_graph.hpp).
class WeightedGraph : virtual public Graph {
public:
    // The weight of the edge i -> j.
    // Throws std::invalid_argument if i or j is not a vertex, or if there is
    // no edge from i to j.
    virtual double get_weight(size_t i, size_t j) const = 0;

    // The sum of the weights of the edges path[0] -> path[1] -> ... -> path[n-1];
    // 0 for a path of zero or one vertex. Works on any find_path result.
    // Throws std::invalid_argument if two consecutive vertices have no edge.
    double path_weight(const std::vector<size_t>& path) const;
};
