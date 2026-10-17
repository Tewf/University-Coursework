// The subgraph induced by a subset of vertices, as a read-only view on the parent:
// O(k) and no copy, so a solver can make one per subset.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView : public Graph {
public:
    // The view of `parent` on `vertices`, renumbered 0, 1, ... in increasing
    // order. `parent` must outlive the view.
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

    // A view cannot be changed: all three throw logic_error.
    int addVertex() override;
    void addEdge(int a, int b, int weight) override;
    void removeEdge(int a, int b) override;

    // As an AdjacencyListGraph: a view cannot be copied without its parent.
    std::unique_ptr<Graph> copy() const override;

    // The parent's number of the view's vertex a.
    int originalVertex(int a) const;

private:
    const Graph& parent;
    std::vector<int> kept;
};
