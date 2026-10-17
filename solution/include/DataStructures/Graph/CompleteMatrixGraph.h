// complete graph implementation backed by a flattened adjacency matrix.
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1.

#pragma once

#include "DataStructures/Graph/AdjacencyMatrix.h"
#include "DataStructures/Graph/CompleteGraph.h"

#include <memory>
#include <vector>

class CompleteMatrixGraph : public CompleteGraph {
public:
    // initializes a complete graph with zero-weighted edges
    explicit CompleteMatrixGraph(int vertexCount);

    // creates a matrix-backed snapshot of another graph layout; throws std::invalid_argument if the input graph is incomplete
    explicit CompleteMatrixGraph(const Graph& other);

    int vertexCount() const override;
    // returns edge weight; throws std::invalid_argument if requested for a self-loop (u == v)
    int weight(int u, int v) const override;
    // pulls base class vertex addition blocks into scope to prevent symbol shadowing
    using CompleteGraph::addVertex;
    // expands the matrix by one row to accommodate a new vertex with its connections
    int addVertex(const std::vector<int>& weightsToOthers) override;
    std::unique_ptr<Graph> copy() const override;

    // The storage, for code that wants the whole matrix at once.
    const AdjacencyMatrix& adjacencyMatrix() const;

protected:
    void setWeight(int u, int v, int weight) override;

private:
    AdjacencyMatrix matrix;
};
