#pragma once

#include <cstddef>
#include <vector>

#include "graph.hpp"

// A directed graph stored as an adjacency matrix: matrix[i][j] is true when
// there is an edge from i to j. Implements the Graph interface; the methods
// below keep the contracts written in graph.hpp.
// (The class name keeps the handout's spelling, "Adjacence".)
class AdjacenceMatrixGraph : public Graph {
public:
    // A graph whose edges are given by `matrix`, which is copied.
    // Throws std::invalid_argument if the matrix is not square.
    explicit AdjacenceMatrixGraph(const std::vector<std::vector<bool>>& matrix);

    size_t size() const override;
    size_t nb_edges() const override;
    bool edge_exists(size_t i, size_t j) const override;
    std::vector<size_t> get_neighbors(size_t i) const override;

private:
    std::vector<std::vector<bool>> _matrix;
};
