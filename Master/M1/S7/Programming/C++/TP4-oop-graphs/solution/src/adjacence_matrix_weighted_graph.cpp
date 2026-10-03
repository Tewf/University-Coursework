#include "adjacence_matrix_weighted_graph.hpp"

#include <stdexcept>

AdjacenceMatrixWeightedGraph::AdjacenceMatrixWeightedGraph(
    const std::vector<std::vector<double>>& weights) {
    for (size_t i = 0; i < weights.size(); i++) {
        if (weights[i].size() != weights.size()) {
            throw std::invalid_argument("AdjacenceMatrixWeightedGraph: the matrix is not square");
        }
        for (size_t j = 0; j < weights.size(); j++) {
            if (weights[i][j] < 0) {
                throw std::invalid_argument("AdjacenceMatrixWeightedGraph: negative weight");
            }
        }
    }
    _weights = weights;
}

size_t AdjacenceMatrixWeightedGraph::size() const {
    return _weights.size();
}

size_t AdjacenceMatrixWeightedGraph::nb_edges() const {
    size_t count = 0;
    for (size_t i = 0; i < size(); i++) {
        for (size_t j = 0; j < size(); j++) {
            if (_weights[i][j] > 0) {
                count++;
            }
        }
    }
    return count;
}

bool AdjacenceMatrixWeightedGraph::edge_exists(size_t i, size_t j) const {
    check_vertex(i, "AdjacenceMatrixWeightedGraph::edge_exists");
    check_vertex(j, "AdjacenceMatrixWeightedGraph::edge_exists");
    return _weights[i][j] > 0;
}

std::vector<size_t> AdjacenceMatrixWeightedGraph::get_neighbors(size_t i) const {
    check_vertex(i, "AdjacenceMatrixWeightedGraph::get_neighbors");
    std::vector<size_t> neighbors;
    for (size_t j = 0; j < size(); j++) {
        if (_weights[i][j] > 0) {
            neighbors.push_back(j);
        }
    }
    return neighbors;
}

double AdjacenceMatrixWeightedGraph::get_weight(size_t i, size_t j) const {
    if (!edge_exists(i, j)) {
        throw std::invalid_argument("AdjacenceMatrixWeightedGraph::get_weight: no such edge");
    }
    return _weights[i][j];
}

void AdjacenceMatrixWeightedGraph::set_weight(size_t i, size_t j, double weight) {
    check_vertex(i, "AdjacenceMatrixWeightedGraph::set_weight");
    check_vertex(j, "AdjacenceMatrixWeightedGraph::set_weight");
    if (weight < 0) {
        throw std::invalid_argument("AdjacenceMatrixWeightedGraph::set_weight: negative weight");
    }
    _weights[i][j] = weight;
}
