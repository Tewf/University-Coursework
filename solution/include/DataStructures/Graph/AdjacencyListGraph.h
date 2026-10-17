// Undirected graph implementation using adjacency lists for space-efficient storage.
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 

#pragma once

#include "DataStructures/Graph.h"

#include <memory>
#include <utility>
#include <vector>

class AdjacencyListGraph : public Graph {
public:
    // initializes a graph with V vertices and zero edges
    explicit AdjacencyListGraph(int vertexCount);

    // deep-copies an existing graph layout regardless of its underlying storage format
    explicit AdjacencyListGraph(const Graph& other);

    int vertexCount() const override;
    // total edges is the sum of all neighbor list sizes divided by 2 (since graph is undirected)
    int edgeCount() const override;
    //   check both vertices; return whether v is in u's list
    bool edgeExists(int u, int v) const override;
    // returns edge weight; throws std::invalid_argument if the edge does not exist
    int weight(int u, int v) const override;
    // gathers neighbor IDs for vertex u, guaranteed to be sorted in increasing order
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
