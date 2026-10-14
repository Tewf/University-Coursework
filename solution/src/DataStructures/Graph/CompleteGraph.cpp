// The contract and the pseudocode are in include/DataStructures/Graph/CompleteGraph.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-06, from TP4.

#include "DataStructures/Graph/CompleteGraph.h"

#include <stdexcept>

bool CompleteGraph::isComplete() const {
    return true;
}

int CompleteGraph::edgeCount() const {
    int n = vertexCount();
    return n * (n - 1) / 2;
}

bool CompleteGraph::edgeExists(int u, int v) const {
    checkVertex(u, "CompleteGraph::edgeExists");
    checkVertex(v, "CompleteGraph::edgeExists");
    return u != v;
}

std::vector<int> CompleteGraph::neighbours(int u) const {
    checkVertex(u, "CompleteGraph::neighbours");
    std::vector<int> result;
    for (int v = 0; v < vertexCount(); v++) {
        if (v != u) {
            result.push_back(v);
        }
    }
    return result;
}

int CompleteGraph::addVertex() {
    throw std::logic_error("CompleteGraph::addVertex: a vertex joined to nothing would make the "
                           "graph incomplete; give its weights to the others");
}

void CompleteGraph::addEdge(int u, int v, int weight) {
    checkEdgeArguments(u, v, weight, "CompleteGraph::addEdge");
    setWeight(u, v, weight);
}

void CompleteGraph::removeEdge(int, int) {
    throw std::logic_error("CompleteGraph::removeEdge: a complete graph keeps its edges");
}
