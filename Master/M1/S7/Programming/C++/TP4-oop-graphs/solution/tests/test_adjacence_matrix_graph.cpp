#include <gtest/gtest.h>

#include <stdexcept>
#include <vector>

#include "adjacence_matrix_graph.hpp"

// 0 -> 1, 1 -> 0, 1 -> 2: vertex 2 has no way out.
const std::vector<std::vector<bool>> SMALL = {
    {false, true, false}, {true, false, true}, {false, false, false}};

TEST(AdjacenceMatrixGraph, CountsVerticesAndDirectedEdges) {
    const AdjacenceMatrixGraph graph(SMALL);
    EXPECT_EQ(graph.size(), 3u);
    EXPECT_EQ(graph.nb_edges(), 3u);
}

TEST(AdjacenceMatrixGraph, EdgesHaveADirection) {
    const AdjacenceMatrixGraph graph(SMALL);
    EXPECT_TRUE(graph.edge_exists(1, 2));
    EXPECT_FALSE(graph.edge_exists(2, 1));
}

TEST(AdjacenceMatrixGraph, NeighborsAreTheRow) {
    const AdjacenceMatrixGraph graph(SMALL);
    EXPECT_EQ(graph.get_neighbors(1), (std::vector<size_t>{0, 2}));
    EXPECT_TRUE(graph.get_neighbors(2).empty());
}

TEST(AdjacenceMatrixGraph, RefusesANonSquareMatrix) {
    std::vector<std::vector<bool>> ragged = {{false, true}, {true}};
    EXPECT_THROW(AdjacenceMatrixGraph graph(ragged), std::invalid_argument);
}

TEST(AdjacenceMatrixGraph, RefusesUnknownVertices) {
    const AdjacenceMatrixGraph graph(SMALL);
    EXPECT_THROW(graph.edge_exists(0, 3), std::invalid_argument);
    EXPECT_THROW(graph.get_neighbors(3), std::invalid_argument);
}
