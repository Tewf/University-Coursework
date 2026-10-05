// The contract and the pseudocode are in include/DataStructures/Graph.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#include "DataStructures/Graph.h"
#include "DataStructures/Graph/SubgraphView.h"

#include <stdexcept>
#include <string>

int Graph::edgeCount() const {
    return size() * (size() - 1) / 2;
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
    return i != j;
}

std::vector<int> Graph::neighbours(int i) const {
    checkVertex(i, "Graph::neighbours");
    std::vector<int> result;
    for (int j = 0; j < size(); j++) {
        if (j != i) {
            result.push_back(j);
        }
    }
    return result;
}

SubgraphView Graph::inducedSubgraph(const subset::Subset& vertices) const {
    return SubgraphView(*this, vertices);
}
