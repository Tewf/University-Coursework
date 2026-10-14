// The contract and the pseudocode are in
// include/DataStructures/Graph/CompleteMatrixGraph.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4.

#include "DataStructures/Graph/CompleteMatrixGraph.h"

#include <stdexcept>

CompleteMatrixGraph::CompleteMatrixGraph(int vertexCount) : matrix(vertexCount) {
}

CompleteMatrixGraph::CompleteMatrixGraph(const Graph& other) : matrix(other.vertexCount()) {
    if (!other.isComplete()) {
        throw std::invalid_argument("CompleteMatrixGraph: the graph to copy is not complete");
    }
    for (int u = 0; u < other.vertexCount(); u++) {
        for (int v = u + 1; v < other.vertexCount(); v++) {
            matrix.setWeight(u, v, other.weight(u, v));
        }
    }
}

int CompleteMatrixGraph::vertexCount() const {
    return matrix.vertexCount();
}

int CompleteMatrixGraph::weight(int u, int v) const {
    checkVertex(u, "CompleteMatrixGraph::weight");
    checkVertex(v, "CompleteMatrixGraph::weight");
    if (u == v) {
        throw std::invalid_argument("CompleteMatrixGraph::weight: no edge from a vertex to itself");
    }
    return matrix.weight(u, v);
}

int CompleteMatrixGraph::addVertex(const std::vector<int>& weightsToOthers) {
    int n = vertexCount();
    if (static_cast<int>(weightsToOthers.size()) != n) {
        throw std::invalid_argument("CompleteMatrixGraph::addVertex: one weight per existing vertex");
    }
    for (int weight : weightsToOthers) {
        if (weight < 0) {
            throw std::invalid_argument("CompleteMatrixGraph::addVertex: negative weight");
        }
    }
    matrix.addRow();
    for (int v = 0; v < n; v++) {
        matrix.setWeight(n, v, weightsToOthers[static_cast<std::size_t>(v)]);
    }
    return n;
}

std::unique_ptr<Graph> CompleteMatrixGraph::copy() const {
    return std::make_unique<CompleteMatrixGraph>(*this);
}

void CompleteMatrixGraph::setWeight(int u, int v, int weight) {
    matrix.setWeight(u, v, weight);
}

const AdjacencyMatrix& CompleteMatrixGraph::adjacencyMatrix() const {
    return matrix;
}
