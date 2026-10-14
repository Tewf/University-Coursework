// The weights of a complete undirected graph, stored as the lower triangle of
// its adjacency matrix in one flat vector. Graph.h is the type the rest of the
// program uses; this is its storage.
//
// Source: the flat lower-triangle storage is adapted from the `lower_triangle`
// template in the UPDATE section of CodingKnight, "Simple and memory-efficient
// C++ templates for lower-triangle and upper-triangle matrices", Codeforces,
// 2018-07-05, https://codeforces.com/blog/entry/60423 (read on 2026-10-04 through
// its Wayback Machine copy, since Codeforces refuses scripted requests). Changed
// from it: an int matrix rather than a template, vertices numbered from 0 rather
// than 1, and weight() reads (a, b) and (b, a) alike, where the original get()
// returns 0 above the diagonal. The blog states no licence.
//
// Human-written, AI-augmented (DALIA D2) with Claude Opus 5.5 (Anthropic) on
// 2026-09-28, from our first draft of the reader; flat storage added on
// 2026-10-04; renamed from DistanceMatrix with Claude Fable 5.1 on 2026-10-05.

#pragma once

#include <cstddef>
#include <vector>

// A symmetric matrix of integer weights over vertices 0 .. n-1.
class AdjacencyMatrix {
public:
    // A matrix of `vertexCount` vertices, every weight 0 until set.
    //   remember n
    //   allocate n (n + 1) / 2 ints at 0: row 0 holds 1 weight, row 1 holds 2, ...
    explicit AdjacencyMatrix(int vertexCount);

    // The number of vertices, n.
    int vertexCount() const;

    // One more vertex, with weight 0 to every other: the lower triangle grows
    // by one row of n + 1 entries at its end, nothing else moves.
    //   n = n + 1; append n zeros
    void addRow();

    // Stores `weight` between `a` and `b`, in either order.
    //   if a >= b: lowerTriangle[positionOf(a, b)] = weight
    //   else:      lowerTriangle[positionOf(b, a)] = weight
    void setWeight(int a, int b, int weight);

    // The weight between `a` and `b`, in either order; 0 on the diagonal.
    //   same two cases as setWeight, reading instead of writing
    int weight(int a, int b) const;

private:
    // Where the weight between `row` and `column` sits, for row >= column:
    //   the rows above hold 1 + 2 + ... + row = row (row + 1) / 2 weights,
    //   so the position is row (row + 1) / 2 + column
    std::size_t positionOf(int row, int column) const;

    int numberOfVertices = 0;
    // The lower triangle, diagonal included, row after row. The half above the
    // diagonal is not stored since the matrix is symmetric; one vector rather
    // than one per row is a single allocation.
    std::vector<int> lowerTriangle;
};
