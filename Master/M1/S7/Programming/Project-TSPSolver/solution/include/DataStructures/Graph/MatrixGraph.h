// A Graph whose weights are stored, one int per pair, in an AdjacencyMatrix:
// the storage for EDGE_WEIGHT_SECTION instances, whose weights are given and
// cannot be computed, and the fastest one to read. n(n+1)/2 ints: 2 MB at
// pr1002, 1.2 KB at gr24.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4's
// AdjacenceMatrixWeightedGraph.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Graph/AdjacencyMatrix.h"

class MatrixGraph : public Graph {
public:
    // A graph of `vertexCount` vertices with every weight 0, to be filled
    // with setWeight.
    explicit MatrixGraph(int vertexCount);

    // A copy of `other` with every weight stored: what a solver builds when
    // it will read the weights many times and n is small, e.g. Held-Karp
    // on a CoordinatesGraph, so the formula is computed once per pair.
    //   matrix = AdjacencyMatrix(other.size())
    //   for i < j: matrix.setWeight(i, j, other.weight(i, j))
    explicit MatrixGraph(const Graph& other);

    int size() const override;

    //   check both vertices; return matrix.weight(i, j)
    int weight(int i, int j) const override;

    // Sets the weight of {i, j} in both directions. Throws
    // std::invalid_argument when i or j is not a vertex or weight < 0.
    void setWeight(int i, int j, int weight);

    // The storage, for code that wants the whole matrix at once.
    const AdjacencyMatrix& adjacencyMatrix() const;

private:
    AdjacencyMatrix matrix;
};
