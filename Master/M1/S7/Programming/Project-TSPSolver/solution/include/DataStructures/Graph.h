// An undirected graph with integer edge weights on the vertices 0 .. n-1:
// what every storage of Graph/ offers, whatever it stores, and what every
// algorithm takes. Any graph, complete or not; CompleteGraph.h is the
// subclass for the complete ones, which the instances of the subject are.
//
// The interface follows the Boost Graph Library's, in this project's names
// (https://www.boost.org/doc/libs/latest/libs/graph/doc/html/graph/index.html,
// the MutableGraph and AdjacencyMatrix concepts), so the vocabulary is the
// one the field uses:
//
//   Boost                    here
//   num_vertices(g)          vertexCount()
//   num_edges(g)             edgeCount()
//   edge(u, v, g).second     edgeExists(u, v)
//   get(edge_weight, g, e)   weight(u, v)
//   adjacent_vertices(u, g)  neighbours(u)
//   add_vertex(g)            addVertex()
//   add_edge(u, v, w, g)     addEdge(u, v, w)
//   remove_edge(u, v, g)     removeEdge(u, v)
//   copy_graph(g, h)         copy(), and each storage's constructor from a Graph
//
// remove_vertex is left out, as Boost's adjacency_matrix leaves it out: the
// solvers never remove a city. The base class follows our TP4 Graph
// (C++/TP4-oop-graphs/solution): pure virtual questions, the checks shared.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4 and the partner's note; made general on 2026-10-06.

#pragma once

#include "DataStructures/Subset.h"

#include <memory>
#include <vector>

class SubgraphView;

class Graph {
public:
    // Virtual so that a derived graph destroyed through a Graph pointer runs
    // its own destructor.
    virtual ~Graph() = default;

    // --- questions, answered by each storage ---

    // The number of vertices, n.
    virtual int vertexCount() const = 0;

    // The number of edges {u, v}, u != v, each counted once.
    virtual int edgeCount() const = 0;

    // True if u and v are joined. Throws std::invalid_argument when u or v is
    // not a vertex.
    virtual bool edgeExists(int u, int v) const = 0;

    // The weight of the edge {u, v}. Throws std::invalid_argument when u or v
    // is not a vertex, or when there is no such edge (u == v included).
    virtual int weight(int u, int v) const = 0;

    // The vertices joined to u, in increasing order.
    virtual std::vector<int> neighbours(int u) const = 0;

    // --- changes ---

    // Adds a vertex joined to nothing and returns its number, n before the call.
    virtual int addVertex() = 0;

    // Joins u and v with `weight`, or changes the weight if they are joined.
    // Throws std::invalid_argument when u or v is not a vertex, u == v, or
    // weight < 0.
    virtual void addEdge(int u, int v, int weight) = 0;

    // Removes the edge {u, v}; nothing happens when there is none. Throws
    // std::invalid_argument when u or v is not a vertex.
    virtual void removeEdge(int u, int v) = 0;

    // --- copies ---

    // A new graph of the same storage with the same vertices, edges and
    // weights, owned by the caller: Boost's copy_graph. To copy into another
    // storage, use that storage's constructor from a Graph.
    virtual std::unique_ptr<Graph> copy() const = 0;

    // --- answered here once, from the questions above ---

    // Whether u is one of 0 .. n-1.
    bool hasVertex(int u) const;

    // True when every pair of distinct vertices is joined.
    //   return edgeCount() == n (n - 1) / 2
    // CompleteGraph overrides it with `true`, so there it costs nothing.
    virtual bool isComplete() const;

    // The subgraph on the vertices of `vertices`, renumbered 0, 1, ... in
    // increasing order of the original numbers. A view: it reads this graph
    // and copies no edge, so it must not outlive this graph.
    //   return SubgraphView(*this, vertices)
    SubgraphView inducedSubgraph(const subset::Subset& vertices) const;

protected:
    // Throws std::invalid_argument naming `where` when u is not a vertex.
    // Shared so every storage refuses bad vertices alike.
    void checkVertex(int u, const char* where) const;

    // The three checks of addEdge, shared the same way.
    void checkEdgeArguments(int u, int v, int weight, const char* where) const;
};
