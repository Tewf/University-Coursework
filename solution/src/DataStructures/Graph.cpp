// The contract and the pseudocode are in include/DataStructures/Graph.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#include "DataStructures/Graph.h"

#include <stdexcept>
#include <string>

Graph::Graph(int vertexCount) : weights(vertexCount) {
}

int Graph::size() const {
    return weights.vertexCount();
}

int Graph::edgeCount() const {
    int count = 0;
    for (int i = 0; i < size(); i++) {
        for (int j = i + 1; j < size(); j++) {
            if (weights.weight(i, j) > 0) {
                count++;
            }
        }
    }
    return count;
}

bool Graph::hasVertex(int i) const {
    return i >= 0 && i < size();
}

void Graph::checkVertex(int i, const char* where) const {
    if (!hasVertex(i)) {
        throw std::invalid_argument(std::string(where) + ": " + std::to_string(i) + " is not a vertex");
    }
}

bool Graph::edgeExists(int i, int j) const {
    checkVertex(i, "Graph::edgeExists");
    checkVertex(j, "Graph::edgeExists");
    return i != j && weights.weight(i, j) > 0;
}

std::vector<int> Graph::neighbours(int i) const {
    checkVertex(i, "Graph::neighbours");
    std::vector<int> result;
    for (int j = 0; j < size(); j++) {
        if (edgeExists(i, j)) {
            result.push_back(j);
        }
    }
    return result;
}

int Graph::weight(int i, int j) const {
    checkVertex(i, "Graph::weight");
    checkVertex(j, "Graph::weight");
    return weights.weight(i, j);
}

void Graph::setWeight(int i, int j, int weight) {
    checkVertex(i, "Graph::setWeight");
    checkVertex(j, "Graph::setWeight");
    if (weight < 0) {
        throw std::invalid_argument("Graph::setWeight: negative weight");
    }
    weights.setWeight(i, j, weight);
}

bool Graph::isComplete() const {
    return edgeCount() == size() * (size() - 1) / 2;
}

Graph Graph::inducedSubgraph(const subset::Subset& vertices) const {
    std::vector<int> kept;
    for (auto it = vertices.begin(); it != vertices.end(); ++it) {
        kept.push_back(static_cast<int>(*it));
    }
    Graph sub(static_cast<int>(kept.size()));
    for (std::size_t a = 0; a < kept.size(); a++) {
        for (std::size_t b = a + 1; b < kept.size(); b++) {
            sub.setWeight(static_cast<int>(a), static_cast<int>(b), weight(kept[a], kept[b]));
        }
    }
    return sub;
}

const AdjacencyMatrix& Graph::adjacencyMatrix() const {
    return weights;
}
