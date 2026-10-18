// Lower triangle of a symmetric int matrix in one flat vector. The index formula
// is adapted from CodingKnight, codeforces.com/blog/entry/60423 (2018).
// AI-assisted with Claude Code (Anthropic) on 2026-09-28, 2026-10-04 and 2026-10-05. DALIA D2, see the report.

#pragma once

#include <cstddef>
#include <vector>

// A symmetric matrix of integer weights over vertices 0 .. n-1. Neither accessor
// checks its arguments: the Graph around it does, and the storage stays fast.
class AdjacencyMatrix {
public:
    // `vertexCount` vertices, every weight 0 until set.
    //   allocate n (n + 1) / 2 ints at 0: row 0 holds 1 weight, row 1 holds 2, ...
    explicit AdjacencyMatrix(int vertexCount);

    // The number of vertices, n.
    int vertexCount() const;

    // One more vertex, weight 0 to every other.
    //   n = n + 1; append n zeros (one more row at the end, nothing else moves)
    void addRow();

    // Stores `weight` between `a` and `b`, in either order.
    //   if a >= b: lowerTriangle[positionOf(a, b)] = weight
    //   else:      lowerTriangle[positionOf(b, a)] = weight
    void setWeight(int a, int b, int weight);

    // The weight between `a` and `b`, in either order; 0 on the diagonal.
    int weight(int a, int b) const;

private:
    // Where the weight between `row` and `column` sits, for row >= column:
    //   the rows above hold 1 + 2 + ... + row = row (row + 1) / 2 weights,
    //   so the position is row (row + 1) / 2 + column
    std::size_t positionOf(int row, int column) const;

    int numberOfVertices = 0;
    // The lower triangle, diagonal included, row after row: the matrix is
    // symmetric, so the upper half is not stored.
    std::vector<int> lowerTriangle;
};
