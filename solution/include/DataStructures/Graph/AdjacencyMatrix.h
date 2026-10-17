// symmetric matrix of integer weights stored as a flat lower-triangular vector.
// source: the flat lower-triangle index mapping is adapted from codingknight's 
// `lower_triangle` post on codeforces (2018-07-05), modified here from a template 
// to a concrete int matrix with 0-based indexing and bidirectional weight lookups.
// human-written, AI-augmented (DALIA D2) with Claude Opus 5.5.

#pragma once

#include <cstddef>
#include <vector>

// A symmetric matrix of integer weights over vertices 0 .. n-1.
class AdjacencyMatrix {
public:
    // allocates a zero-initialized flat buffer of size n * (n + 1) / 2 to hold the triangular layout
    explicit AdjacencyMatrix(int vertexCount);

    // the number of vertices, n.
    int vertexCount() const;

    // appends a new vertex by growing the flat vector array by one row of entries at its end
    void addRow();

    // stores `weight` between `a` and `b`, in either order.
    //   if a >= b: lowerTriangle[positionOf(a, b)] = weight
    //   else:      lowerTriangle[positionOf(b, a)] = weight
    void setWeight(int a, int b, int weight);

    // reads the internal triangular slice symmetrically, returning 0 on the main diagonal
    int weight(int a, int b) const;

private:
    // maps a 2d (row, column) query into a flat 1d index using the formula: row * (row + 1) / 2 + column
    std::size_t positionOf(int row, int column) const;

    int numberOfVertices = 0;
    // contiguous 1d backing vector containing the diagonal and lower-triangular weights row by row
    std::vector<int> lowerTriangle;
};
