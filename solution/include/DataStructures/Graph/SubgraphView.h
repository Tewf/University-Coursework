// The subgraph of a Graph induced by a subset of its vertices, as a view:
// it keeps the kept vertices' numbers and reads the parent's weights, so it
// costs O(k) and copies nothing. Built by Graph::inducedSubgraph(); the
// is why it must not allocate k^2 ints each time.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Subset.h"

#include <vector>

class SubgraphView : public Graph {
public:
    // The view of `parent` on `vertices`, renumbered 0, 1, ... in increasing
    // order of the original numbers. `parent` must outlive the view.
    //   kept = the elements of vertices in increasing order (its iterator)
    SubgraphView(const Graph& parent, const subset::Subset& vertices);

    int size() const override;

    //   check both vertices; return parent.weight(kept[a], kept[b])
    int weight(int a, int b) const override;

    // The parent's number of the view's vertex a.
    int originalVertex(int a) const;

private:
    const Graph& parent;
    std::vector<int> kept;
};
