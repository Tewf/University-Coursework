// The contract and the pseudocode are in include/DataStructures/Graph/SubgraphView.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05.

#include "DataStructures/Graph/SubgraphView.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"

#include <stdexcept>

SubgraphView::SubgraphView(const Graph& parent, const subset::Subset& vertices) : parent(parent) {
    for (auto it = vertices.begin(); it != vertices.end(); ++it) {
        kept.push_back(static_cast<int>(*it));
    }
}

int SubgraphView::vertexCount() const {
    return static_cast<int>(kept.size());
}

int SubgraphView::edgeCount() const {
    int count = 0;
    for (int a = 0; a < vertexCount(); a++) {
        for (int b = a + 1; b < vertexCount(); b++) {
            if (edgeExists(a, b)) {
                count++;
            }
        }
    }
    return count;
}

bool SubgraphView::edgeExists(int a, int b) const {
    checkVertex(a, "SubgraphView::edgeExists");
    checkVertex(b, "SubgraphView::edgeExists");
    return parent.edgeExists(kept[static_cast<std::size_t>(a)], kept[static_cast<std::size_t>(b)]);
}

int SubgraphView::weight(int a, int b) const {
    checkVertex(a, "SubgraphView::weight");
    checkVertex(b, "SubgraphView::weight");
    return parent.weight(kept[static_cast<std::size_t>(a)], kept[static_cast<std::size_t>(b)]);
}

std::vector<int> SubgraphView::neighbours(int a) const {
    checkVertex(a, "SubgraphView::neighbours");
    std::vector<int> result;
    for (int b = 0; b < vertexCount(); b++) {
        if (b != a && edgeExists(a, b)) {
            result.push_back(b);
        }
    }
    return result;
}

int SubgraphView::addVertex() {
    throw std::logic_error("SubgraphView::addVertex: a view cannot be changed");
}

void SubgraphView::addEdge(int, int, int) {
    throw std::logic_error("SubgraphView::addEdge: a view cannot be changed");
}

void SubgraphView::removeEdge(int, int) {
    throw std::logic_error("SubgraphView::removeEdge: a view cannot be changed");
}

std::unique_ptr<Graph> SubgraphView::copy() const {
    return std::make_unique<AdjacencyListGraph>(*this);
}

int SubgraphView::originalVertex(int a) const {
    checkVertex(a, "SubgraphView::originalVertex");
    return kept[static_cast<std::size_t>(a)];
}
