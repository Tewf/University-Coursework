// The general storage: one list of (neighbour, weight) per vertex, O(n + m)
// space, which is what a graph that is not complete should cost. Boost's
// adjacency_list with an undirected, weighted edge. Reading a weight scans
// one list, O(degree), so the solvers copy a complete graph of this storage
// into a CompleteMatrixGraph before their inner loops.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-06.

#pragma once

#include "DataStructures/Graph.h"

#include <memory>
#include <utility>
#include <vector>

class AdjacencyListGraph : public Graph {
public:
    // `vertexCount` vertices and no edge.
    explicit AdjacencyListGraph(int vertexCount);

    // A copy of `other`, whatever its storage.
    //   lists = other.vertexCount() empty lists
    //   for u in 0 .. n-1, for v in other.neighbours(u) with v > u:
    //     addEdge(u, v, other.weight(u, v))
    explicit AdjacencyListGraph(const Graph& other);

    int vertexCount() const override;
    //   sum of the list sizes, divided by 2 (each edge sits in two lists)
    int edgeCount() const override;
    //   check both vertices; return whether v is in u's list
    bool edgeExists(int u, int v) const override;
    //   check both vertices; find v in u's list; std::invalid_argument if absent
    int weight(int u, int v) const override;
    //   the first members of u's list, sorted
    std::vector<int> neighbours(int u) const override;

    //   append an empty list; return its index
    int addVertex() override;
    //   checkEdgeArguments; if v is in u's list: change the weight in both
    //   lists; else: push (v, weight) on u's list and (u, weight) on v's
    void addEdge(int u, int v, int weight) override;
    //   check both vertices; erase v from u's list and u from v's, if present
    void removeEdge(int u, int v) override;

    std::unique_ptr<Graph> copy() const override;

private:
    // An entry of the list of u: the vertex at the other end and the weight.
    using Entry = std::pair<int, int>;

    // The entry for v in u's list, or the list's end.
    std::vector<Entry>::iterator find(int u, int v);
    std::vector<Entry>::const_iterator find(int u, int v) const;

    std::vector<std::vector<Entry>> lists;
};
