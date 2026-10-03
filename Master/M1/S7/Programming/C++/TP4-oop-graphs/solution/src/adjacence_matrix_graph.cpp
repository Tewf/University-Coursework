#include "adjacence_matrix_graph.hpp"

#include <stdexcept>

AdjacenceMatrixGraph::AdjacenceMatrixGraph(const std::vector<std::vector<bool>>& matrix) {
    for (size_t i = 0; i < matrix.size(); i++) {
        if (matrix[i].size() != matrix.size()) {
            throw std::invalid_argument("AdjacenceMatrixGraph: the matrix is not square");
        }
    }
    _matrix = matrix;
}

size_t AdjacenceMatrixGraph::size() const {
    return _matrix.size();
}

size_t AdjacenceMatrixGraph::nb_edges() const {
    size_t count = 0;
    for (size_t i = 0; i < size(); i++) {
        for (size_t j = 0; j < size(); j++) {
            if (_matrix[i][j]) {
                count++;
            }
        }
    }
    return count;
}

bool AdjacenceMatrixGraph::edge_exists(size_t i, size_t j) const {
    check_vertex(i, "AdjacenceMatrixGraph::edge_exists");
    check_vertex(j, "AdjacenceMatrixGraph::edge_exists");
    return _matrix[i][j];
}

std::vector<size_t> AdjacenceMatrixGraph::get_neighbors(size_t i) const {
    check_vertex(i, "AdjacenceMatrixGraph::get_neighbors");
    std::vector<size_t> neighbors;
    for (size_t j = 0; j < size(); j++) {
        if (_matrix[i][j]) {
            neighbors.push_back(j);
        }
    }
    return neighbors;
}
