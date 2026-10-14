// The subgraph of a Graph induced by a subset of its vertices, as a view:
// it keeps the kept vertices' numbers and reads the parent, so it costs
// O(k) and copies nothing. Built by Graph::inducedSubgraph(); a method that
// looks at many subsets makes one per subset, which is why it must not
// allocate k^2 ints each time. Read-only: the changes throw.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView : public Graph {
public:
    // The view of `parent` on `vertices`, renumbered 0, 1, ... in increasing
    // order of the original numbers. `parent` must outlive the view.
    //   kept = the elements of vertices in increasing order (its iterator)
    SubgraphView(const Graph& parent, const subset::Subset& vertices);

    int vertexCount() const override;
    //   count the pairs a < b with edgeExists(a, b)
    int edgeCount() const override;
    //   check both; return parent.edgeExists(kept[a], kept[b])
    bool edgeExists(int a, int b) const override;
    //   check both; return parent.weight(kept[a], kept[b])
    int weight(int a, int b) const override;
    //   the b != a with edgeExists(a, b), increasing
    std::vector<int> neighbours(int a) const override;

    // A view cannot be changed: all three throw std::logic_error.
    int addVertex() override;
    void addEdge(int a, int b, int weight) override;
    void removeEdge(int a, int b) override;

    // A copy of the view as an AdjacencyListGraph: the view itself cannot be
    // copied without its parent, and a copy is what one wants to keep.
    std::unique_ptr<Graph> copy() const override;

    // The parent's number of the view's vertex a.
    int originalVertex(int a) const;

private:
    const Graph& parent;
    std::vector<int> kept;
};
