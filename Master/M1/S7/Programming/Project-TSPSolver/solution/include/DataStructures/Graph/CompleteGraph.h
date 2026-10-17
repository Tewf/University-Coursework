// A graph where every two distinct vertices are joined, as every instance is:
// isComplete() is true by construction and the changes that would break it throw.
// From our TP4 CompleteGraph.
// AI-assisted with Claude Code (Anthropic) on 2026-10-06. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"

#include <vector>

class CompleteGraph : public Graph {
public:
    // Always true, and final.
    bool isComplete() const final;

    // n (n - 1) / 2.
    int edgeCount() const final;

    // True when u != v.
    //   check both vertices; return u != v
    bool edgeExists(int u, int v) const final;

    // Every vertex but u, in increasing order.
    std::vector<int> neighbours(int u) const final;

    // Refused (logic_error): a vertex joined to nothing is not complete.
    // Use addVertex(weightsToOthers).
    int addVertex() final;

    // Adds a vertex joined to every existing one, weightsToOthers[v] its weight
    // to v; returns its number. invalid_argument if not n weights or one < 0.
    //   check the size and the signs
    //   number = storage's new vertex; set each weight; return number
    virtual int addVertex(const std::vector<int>& weightsToOthers) = 0;

    // The edge exists already, so this only changes its weight.
    //   checkEdgeArguments; setWeight(u, v, weight)
    void addEdge(int u, int v, int weight) final;

    // Refused (logic_error): a complete graph keeps its edges.
    void removeEdge(int u, int v) final;

protected:
    // The write behind addEdge, arguments already checked.
    virtual void setWeight(int u, int v, int weight) = 0;
};
