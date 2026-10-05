// The contract and the pseudocode are in include/DataStructures/Graph/SubgraphView.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "DataStructures/Graph/SubgraphView.h"

SubgraphView::SubgraphView(const Graph& parent, const subset::Subset& vertices) : parent(parent) {
    for (auto it = vertices.begin(); it != vertices.end(); ++it) {
        kept.push_back(static_cast<int>(*it));
    }
}

int SubgraphView::size() const {
    return static_cast<int>(kept.size());
}

int SubgraphView::weight(int a, int b) const {
    checkVertex(a, "SubgraphView::weight");
    checkVertex(b, "SubgraphView::weight");
    return parent.weight(kept[static_cast<std::size_t>(a)], kept[static_cast<std::size_t>(b)]);
}

int SubgraphView::originalVertex(int a) const {
    checkVertex(a, "SubgraphView::originalVertex");
    return kept[static_cast<std::size_t>(a)];
}
