// The contract and the pseudocode are in
// include/DataStructures/Graph/AdjacencyListGraph.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-06.

#include "DataStructures/Graph/AdjacencyListGraph.h"

#include <algorithm>
#include <stdexcept>

namespace {
std::size_t index(int u) {
    return static_cast<std::size_t>(u);
}
} // namespace

AdjacencyListGraph::AdjacencyListGraph(int vertexCount) : lists(index(vertexCount)) {
}

AdjacencyListGraph::AdjacencyListGraph(const Graph& other) : lists(index(other.vertexCount())) {
    for (int u = 0; u < other.vertexCount(); u++) {
        for (int v : other.neighbours(u)) {
            if (v > u) {
                addEdge(u, v, other.weight(u, v));
            }
        }
    }
}

int AdjacencyListGraph::vertexCount() const {
    return static_cast<int>(lists.size());
}

int AdjacencyListGraph::edgeCount() const {
    std::size_t total = 0;
    for (const auto& list : lists) {
        total += list.size();
    }
    return static_cast<int>(total / 2);
}

std::vector<AdjacencyListGraph::Entry>::iterator AdjacencyListGraph::find(int u, int v) {
    auto& list = lists[index(u)];
    return std::find_if(list.begin(), list.end(), [v](const Entry& entry) { return entry.first == v; });
}

std::vector<AdjacencyListGraph::Entry>::const_iterator AdjacencyListGraph::find(int u, int v) const {
    const auto& list = lists[index(u)];
    return std::find_if(list.begin(), list.end(), [v](const Entry& entry) { return entry.first == v; });
}

bool AdjacencyListGraph::edgeExists(int u, int v) const {
    checkVertex(u, "AdjacencyListGraph::edgeExists");
    checkVertex(v, "AdjacencyListGraph::edgeExists");
    return find(u, v) != lists[index(u)].end();
}

int AdjacencyListGraph::weight(int u, int v) const {
    checkVertex(u, "AdjacencyListGraph::weight");
    checkVertex(v, "AdjacencyListGraph::weight");
    auto entry = find(u, v);
    if (entry == lists[index(u)].end()) {
        throw std::invalid_argument("AdjacencyListGraph::weight: no such edge");
    }
    return entry->second;
}

std::vector<int> AdjacencyListGraph::neighbours(int u) const {
    checkVertex(u, "AdjacencyListGraph::neighbours");
    std::vector<int> result;
    for (const Entry& entry : lists[index(u)]) {
        result.push_back(entry.first);
    }
    std::sort(result.begin(), result.end());
    return result;
}

int AdjacencyListGraph::addVertex() {
    lists.emplace_back();
    return vertexCount() - 1;
}

void AdjacencyListGraph::addEdge(int u, int v, int weight) {
    checkEdgeArguments(u, v, weight, "AdjacencyListGraph::addEdge");
    auto fromU = find(u, v);
    if (fromU != lists[index(u)].end()) {
        fromU->second = weight;
        find(v, u)->second = weight;
        return;
    }
    lists[index(u)].emplace_back(v, weight);
    lists[index(v)].emplace_back(u, weight);
}

void AdjacencyListGraph::removeEdge(int u, int v) {
    checkVertex(u, "AdjacencyListGraph::removeEdge");
    checkVertex(v, "AdjacencyListGraph::removeEdge");
    auto fromU = find(u, v);
    if (fromU == lists[index(u)].end()) {
        return;
    }
    lists[index(u)].erase(fromU);
    lists[index(v)].erase(find(v, u));
}

std::unique_ptr<Graph> AdjacencyListGraph::copy() const {
    return std::make_unique<AdjacencyListGraph>(*this);
}
