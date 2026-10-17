// base class for graphs where every distinct vertex pair is connected.
// human-written, AI-augmented (DALIA D2) with Claude Fable 5.1.

#pragma once

#include "DataStructures/Graph.h"
#include <vector>

class CompleteGraph : public Graph {
public:
    // always returns true since completeness is guaranteed by this class
    bool isComplete() const final;

    // returns total edges computed directly using the clique formula n * (n - 1) / 2
    int edgeCount() const final;

    // returns true as long as u != v, since all distinct nodes connect
    bool edgeExists(int u, int v) const final;

    // gathers every vertex except u itself, sorted in increasing order
    std::vector<int> neighbours(int u) const final;

    // refused: adding a disconnected vertex would break completeness; throws std::logic_error
    int addVertex() final;

    // pure virtual function to add a vertex while providing its edge weights to all existing nodes
    virtual int addVertex(const std::vector<int>& weightsToOthers) = 0;

    // updates an existing edge weight; throws an exception if the edge values are invalid
    void addEdge(int u, int v, int weight) final;

    // refused: removing edges would break completeness; throws std::logic_error
    void removeEdge(int u, int v) final;

protected:
    // low-level backing write routine that sub-classes must implement to store edge values
    virtual void setWeight(int u, int v, int weight) = 0;
};
