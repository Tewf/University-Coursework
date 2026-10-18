// Undirected graph with integer weights on vertices 0..n-1: what every storage
// implements and every solver takes. The interface follows the Boost Graph Library's concepts, in this project's names.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-06. DALIA D2, see the report.

#pragma once

#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView;

class Graph {
public:
    virtual ~Graph() = default;

    // --- read-only queries: pure virtual, every storage implements them ---

    // The number of vertices, n.
    virtual int vertexCount() const = 0;

    // The number of edges {u, v}, u != v, each counted once.
    virtual int edgeCount() const = 0;

    // True if u and v are joined; invalid_argument if u or v is not a vertex.
    virtual bool edgeExists(int u, int v) const = 0;

    // The weight of {u, v}; invalid_argument if it is not an edge (u == v included).
    virtual int weight(int u, int v) const = 0;

    // The vertices joined to u, in increasing order.
    virtual std::vector<int> neighbours(int u) const = 0;

    // --- changes: pure virtual ---

    // Adds a vertex joined to nothing and returns its number, n before the call.
    virtual int addVertex() = 0;

    // Joins u and v, or changes the weight; invalid_argument if u == v or weight < 0.
    virtual void addEdge(int u, int v, int weight) = 0;

    // Removes {u, v}; nothing happens when there is none.
    virtual void removeEdge(int u, int v) = 0;

    // --- copy: pure virtual ---

    // A copy in the same storage, owned by the caller. For another storage,
    // use that storage's constructor from a Graph.
    virtual std::unique_ptr<Graph> copy() const = 0;

    // --- implemented here once, from the queries above ---

    // Whether u is one of 0 .. n-1.
    bool hasVertex(int u) const;

    //   return edgeCount() == n (n - 1) / 2   (CompleteGraph overrides with true)
    virtual bool isComplete() const;

    // The subgraph on `vertices`, renumbered 0, 1, ... in increasing order.
    // A view: it reads this graph and copies nothing, so it must not outlive it.
    SubgraphView inducedSubgraph(const subset::Subset& vertices) const;

protected:
    // invalid_argument naming `where` when u is not a vertex.
    void checkVertex(int u, const char* where) const;

    // The three checks of addEdge.
    void checkEdgeArguments(int u, int v, int weight, const char* where) const;
};
