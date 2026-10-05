// The contract and the pseudocode are in include/DataStructures/Graph/MatrixGraph.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#include "DataStructures/Graph/MatrixGraph.h"

#include <stdexcept>

MatrixGraph::MatrixGraph(int vertexCount) : matrix(vertexCount) {
}

MatrixGraph::MatrixGraph(const Graph& other) : matrix(other.size()) {
    for (int i = 0; i < other.size(); i++) {
        for (int j = i + 1; j < other.size(); j++) {
            matrix.setWeight(i, j, other.weight(i, j));
        }
    }
}

int MatrixGraph::size() const {
    return matrix.vertexCount();
}

int MatrixGraph::weight(int i, int j) const {
    checkVertex(i, "MatrixGraph::weight");
    checkVertex(j, "MatrixGraph::weight");
    return matrix.weight(i, j);
}

void MatrixGraph::setWeight(int i, int j, int weight) {
    checkVertex(i, "MatrixGraph::setWeight");
    checkVertex(j, "MatrixGraph::setWeight");
    if (weight < 0) {
        throw std::invalid_argument("MatrixGraph::setWeight: negative weight");
    }
    matrix.setWeight(i, j, weight);
}

const AdjacencyMatrix& MatrixGraph::adjacencyMatrix() const {
    return matrix;
}
