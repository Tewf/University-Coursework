// The lower-triangle storage: zero at start, one weight for both orders.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Graph/AdjacencyMatrix.h"

TEST(AdjacencyMatrix, StartsAtZeroAndCountsVertices) {
    const AdjacencyMatrix matrix(4);
    EXPECT_EQ(matrix.vertexCount(), 4);
    EXPECT_EQ(matrix.weight(2, 3), 0);
}

TEST(AdjacencyMatrix, ReadsBothOrdersAlike) {
    AdjacencyMatrix matrix(3);
    matrix.setWeight(0, 2, 7);
    matrix.setWeight(2, 1, 5);
    EXPECT_EQ(matrix.weight(2, 0), 7);
    EXPECT_EQ(matrix.weight(0, 2), 7);
    EXPECT_EQ(matrix.weight(1, 2), 5);
}
