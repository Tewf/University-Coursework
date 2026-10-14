// A CompleteGraph whose weights are stored, one int per pair, in an
// AdjacencyMatrix: the storage for EDGE_WEIGHT_SECTION instances, whose
// weights are given and cannot be computed, and the fastest one to read.
// n(n+1)/2 ints: 2 MB at pr1002, 1.2 KB at gr24. No edge needs a presence
// bit, since every pair is an edge.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4's AdjacenceMatrixWeightedGraph; made a CompleteGraph on
// 2026-10-06.

#pragma once

#include "DataStructures/Graph/AdjacencyMatrix.h"
#include "DataStructures/Graph/CompleteGraph.h"

#include <memory>
#include <vector>

class CompleteMatrixGraph : public CompleteGraph {
public:
    // A complete graph of `vertexCount` vertices with every weight 0, to be
    // filled with addEdge.
    explicit CompleteMatrixGraph(int vertexCount);

    // A copy of `other` with every weight stored: what a solver builds when
    // it will read the weights many times and n is small, e.g. Held-Karp on
    // a CoordinatesGraph, so the formula is computed once per pair. Throws
    // std::invalid_argument when `other` is not complete.
    //   if not other.isComplete(): throw
    //   for u < v: matrix.setWeight(u, v, other.weight(u, v))
    explicit CompleteMatrixGraph(const Graph& other);

    int vertexCount() const override;
    //   check both vertices; if u == v: std::invalid_argument; return matrix.weight(u, v)
    int weight(int u, int v) const override;
    // Keeps CompleteGraph::addVertex() visible beside the overload below,
    // so the refusal is reachable and not hidden by name.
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
