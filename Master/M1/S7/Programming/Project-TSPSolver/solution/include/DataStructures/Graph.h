// The graph of an instance: the cities are the vertices, the distances the
// edge weights. Complete and undirected, as the subject assumes, and stored
// as an adjacency matrix (Graph/AdjacencyMatrix.h). The method set follows
// our TP4 graphs (C++/TP4-oop-graphs/solution, AdjacenceMatrixWeightedGraph),
// without the abstract base class: this project has one kind of graph.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from the
// placeholder notes of 2026-10-05 and TP4.

#pragma once

#include "DataStructures/Graph/AdjacencyMatrix.h"
#include "DataStructures/Subset.h"

#include <vector>

class Graph {
public:
    // A graph of `vertexCount` vertices and no edge: every weight 0.
    explicit Graph(int vertexCount);

    // The number of vertices.
    int size() const;

    // The number of edges: pairs {i, j}, i < j, with a weight > 0.
    //   count = 0; for i < j: if weight(i, j) > 0: count++
    int edgeCount() const;

    // Whether vertex `i` is one of 0 .. size()-1.
    bool hasVertex(int i) const;

    // True if i and j are joined: different, and of positive weight.
    //   check both vertices (std::invalid_argument otherwise)
    //   return i != j and weight(i, j) > 0
    bool edgeExists(int i, int j) const;

    // The vertices joined to i, in increasing order.
    //   for j in 0 .. n-1: if edgeExists(i, j): append j
    std::vector<int> neighbours(int i) const;

    // The weight of the edge {i, j}, 0 when there is none or i == j.
    //   check both vertices, then read the matrix
    int weight(int i, int j) const;

    // Sets the weight of {i, j} in both directions; 0 removes the edge.
    //   check both vertices and weight >= 0 (std::invalid_argument otherwise)
    //   write the matrix
    void setWeight(int i, int j, int weight);

    // True when every pair of distinct vertices is joined, which every
    // instance of the subject satisfies and the solvers rely on.
    //   return edgeCount() == n (n - 1) / 2
    bool isComplete() const;

    // The subgraph on the vertices of `vertices`, renumbered 0, 1, ... in the
    // increasing order of the original numbers. Used by the heuristic that
    //   kept = the elements of `vertices`, increasing (its iterator gives them so)
    //   sub = Graph(kept.size())
    //   for a < b in 0 .. kept.size()-1: sub.setWeight(a, b, weight(kept[a], kept[b]))
    //   return sub
    Graph inducedSubgraph(const subset::Subset& vertices) const;

    // The storage, for code that wants the whole matrix at once.
    const AdjacencyMatrix& adjacencyMatrix() const;

private:
    // Throws std::invalid_argument naming `where` when i is not a vertex.
    void checkVertex(int i, const char* where) const;

    AdjacencyMatrix weights;
};
