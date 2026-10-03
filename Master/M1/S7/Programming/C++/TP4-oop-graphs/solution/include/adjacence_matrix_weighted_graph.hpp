#pragma once

#include <cstddef>
#include <vector>

#include "weighted_graph.hpp"

// A directed weighted graph stored as a matrix of weights: weights[i][j] > 0
// is an edge i -> j of that weight, and 0 means no edge. Implements the
// WeightedGraph interface with the contracts written in graph.hpp and
// weighted_graph.hpp.
class AdjacenceMatrixWeightedGraph : public WeightedGraph {
public:
    // A graph whose edges and weights are given by `weights`, which is copied.
    // Throws std::invalid_argument if the matrix is not square or holds a
    // negative weight.
    explicit AdjacenceMatrixWeightedGraph(const std::vector<std::vector<double>>& weights);

    size_t size() const override;
    size_t nb_edges() const override;
    bool edge_exists(size_t i, size_t j) const override;
    std::vector<size_t> get_neighbors(size_t i) const override;
    double get_weight(size_t i, size_t j) const override;

    // Adds the edge i -> j with weight `weight`, or changes its weight if it
    // exists; a weight of 0 removes the edge.
    // Throws std::invalid_argument if i or j is not a vertex or weight < 0.
    void set_weight(size_t i, size_t j, double weight);

private:
    std::vector<std::vector<double>> _weights;
};
