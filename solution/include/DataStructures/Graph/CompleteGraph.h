// A graph with an edge between every two distinct vertices: what every
// instance of the subject is, and what every solver requires. Being complete
// is a property of the class, not something to recompute: isComplete() is
// true, the edge questions follow from vertexCount() alone, and the changes
// that would break completeness are refused. Our TP4 CompleteGraph, with the
// refusals added.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-06, from TP4.

#pragma once

#include "DataStructures/Graph.h"

#include <vector>

class CompleteGraph : public Graph {
public:
    // Always true, and final: no storage below can lose an edge.
    bool isComplete() const final;

    // n (n - 1) / 2.
    int edgeCount() const final;

    // True when u != v.
    //   check both vertices; return u != v
    bool edgeExists(int u, int v) const final;

    // Every vertex but u, in increasing order.
    std::vector<int> neighbours(int u) const final;

    // Refused: a vertex joined to nothing would make the graph incomplete.
    // Throws std::logic_error. Use addVertex(weightsToOthers) instead.
    int addVertex() final;

    // Adds a vertex joined to every existing one, weightsToOthers[v] being
    // its weight to v; returns its number. Throws std::invalid_argument when
    // the vector has not exactly n weights or holds a negative one.
    //   check the size and the signs
    //   number = storage's new vertex; set each weight; return number
    virtual int addVertex(const std::vector<int>& weightsToOthers) = 0;

    // Changes the weight of {u, v}: the edge exists already, so this can
    // only change its weight (the Graph contract, minus the joining).
    //   checkEdgeArguments; setWeight(u, v, weight)
    void addEdge(int u, int v, int weight) final;

    // Refused: throws std::logic_error. A complete graph keeps its edges.
    void removeEdge(int u, int v) final;

protected:
    // What a complete storage must provide besides the Graph questions: the
    // write behind addEdge, arguments already checked.
    virtual void setWeight(int u, int v, int weight) = 0;
};
