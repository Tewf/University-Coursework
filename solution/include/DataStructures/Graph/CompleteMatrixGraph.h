// CompleteGraph with the weights stored in an AdjacencyMatrix: the storage for
// EDGE_WEIGHT_SECTION instances, and the fastest to read (n(n+1)/2 ints).
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-06. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph/AdjacencyMatrix.h"
#include "DataStructures/Graph/CompleteGraph.h"

#include <memory>
#include <vector>

class CompleteMatrixGraph : public CompleteGraph {
public:
    // `vertexCount` vertices, every weight 0, to be filled with addEdge.
    explicit CompleteMatrixGraph(int vertexCount);

    // A copy of `other` with every weight stored, so a solver that reads them
    // many times (Held-Karp) computes each formula once. invalid_argument if
    // `other` is not complete.
    //   if not other.isComplete(): throw
    //   for u < v: matrix.setWeight(u, v, other.weight(u, v))
    explicit CompleteMatrixGraph(const Graph& other);

    int vertexCount() const override;
    //   check both vertices; if u == v: std::invalid_argument; return matrix.weight(u, v)
    int weight(int u, int v) const override;
    // keeps the refusing addVertex() visible beside the overload
    using CompleteGraph::addVertex;
    //   check weightsToOthers; grow the matrix by one row; copy the row in
    int addVertex(const std::vector<int>& weightsToOthers) override;
    std::unique_ptr<Graph> copy() const override;

    // The storage, for code that wants the whole matrix at once.
    const AdjacencyMatrix& adjacencyMatrix() const;

protected:
    void setWeight(int u, int v, int weight) override;

private:
    AdjacencyMatrix matrix;
};
