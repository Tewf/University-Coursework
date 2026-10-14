// The contract and the pseudocode are in include/DataStructures/Graph.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4.

#include "DataStructures/Graph.h"
#include "DataStructures/Graph/SubgraphView.h"

#include <stdexcept>
#include <string>

bool Graph::hasVertex(int u) const {
    return u >= 0 && u < vertexCount();
}

void Graph::checkVertex(int u, const char* where) const {
    if (!hasVertex(u)) {
        throw std::invalid_argument(std::string(where) + ": " + std::to_string(u) + " is not a vertex");
    }
}

void Graph::checkEdgeArguments(int u, int v, int weight, const char* where) const {
    checkVertex(u, where);
    checkVertex(v, where);
    if (u == v) {
        throw std::invalid_argument(std::string(where) + ": no edge from a vertex to itself");
    }
    if (weight < 0) {
        throw std::invalid_argument(std::string(where) + ": negative weight");
    }
}

bool Graph::isComplete() const {
    int n = vertexCount();
    return edgeCount() == n * (n - 1) / 2;
}

SubgraphView Graph::inducedSubgraph(const subset::Subset& vertices) const {
    return SubgraphView(*this, vertices);
}
