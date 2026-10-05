// The graph of an instance: the cities are the vertices, the distances the
// edge weights. Complete and undirected, as the subject assumes, so the edge
// questions are answered here once for every storage (our TP4's Graph and
// CompleteGraph, C++/TP4-oop-graphs/solution, merged into one class since
// this project has no other kind of graph). What varies is where the weights
// come from, and that is left to the derived classes in Graph/:
//
//   MatrixGraph       explicit weights, n(n+1)/2 ints      O(n^2) space, 1 read
//   CoordinatesGraph  one City per vertex, distance        O(n) space, 1 formula
//                     computed on demand                   per read
//   SubgraphView      a subset of another graph's          O(k) space, 1 read
//                     vertices, renumbered 0 .. k-1        of the parent
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#pragma once

#include "DataStructures/Subset.h"

#include <vector>

class SubgraphView;

class Graph {
public:
    // Virtual so that a derived graph destroyed through a Graph pointer runs
    // its own destructor.
    virtual ~Graph() = default;

    // The number of vertices, n.
    virtual int size() const = 0;

    // The weight of the edge {i, j}; 0 when i == j. Throws std::invalid_argument
    // when i or j is not a vertex. Each storage answers it its own way.
    virtual int weight(int i, int j) const = 0;

    // The number of edges of a complete graph: n (n - 1) / 2.
    int edgeCount() const;

    // Whether i is one of 0 .. n-1.
    bool hasVertex(int i) const;

    // True if i and j are joined: in a complete graph, when they differ.
    //   check both vertices; return i != j
    bool edgeExists(int i, int j) const;

    // Every vertex but i, in increasing order.
    //   check i; for j in 0 .. n-1: if j != i: append j
    std::vector<int> neighbours(int i) const;

    // The subgraph on the vertices of `vertices`, renumbered 0, 1, ... in
    // increasing order of the original numbers. A view: it reads this graph
    // and copies no weight, so it must not outlive this graph.
    //   return SubgraphView(*this, vertices)
    SubgraphView inducedSubgraph(const subset::Subset& vertices) const;

protected:
    // Throws std::invalid_argument naming `where` when i is not a vertex.
    // Shared so every storage refuses bad vertices alike.
    void checkVertex(int i, const char* where) const;
};
