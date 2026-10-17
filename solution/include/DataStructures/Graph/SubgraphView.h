// virtual subgraph view that maps a subset of vertices without copying the parent graph data.
// human-written, ai-augmented (dalia d2) with claude fable 5.1 

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView : public Graph {
public:
    // initializes a read-only view renumbering selected nodes from 0 to k-1; parent graph must outlive this view
    SubgraphView(const Graph& parent, const subset::Subset& vertices);

    int vertexCount() const override;
    
    int edgeCount() const override;

    bool edgeExists(int a, int b) const override;
    int weight(int a, int b) const override;
    
    // returns the virtual neighbor nodes of a sorted in increasing order
    std::vector<int> neighbours(int a) const override;

    // views are immutable; all modification attempts throw std::logic_error
    int addVertex() override;
    void addEdge(int a, int b, int weight) override;
    void removeEdge(int a, int b) override;

    // flattens and converts this transient view state into a concrete, standalone adjacency list instance
    std::unique_ptr<Graph> copy() const override;

    // returns the original base city index associated with virtual node a
    int originalVertex(int a) const;

private:
    const Graph& parent;
    std::vector<int> kept;
};
