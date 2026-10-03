#include <gtest/gtest.h>

#include <stdexcept>
#include <vector>

#include "adjacence_matrix_weighted_graph.hpp"

// 0 -> 1 (2.5), 1 -> 2 (4); 0 means no edge.
const std::vector<std::vector<double>> LINE = {{0, 2.5, 0}, {0, 0, 4}, {0, 0, 0}};

TEST(AdjacenceMatrixWeightedGraph, ZeroMeansNoEdge) {
    const AdjacenceMatrixWeightedGraph graph(LINE);
    EXPECT_EQ(graph.nb_edges(), 2u);
    EXPECT_TRUE(graph.edge_exists(0, 1));
    EXPECT_FALSE(graph.edge_exists(1, 0));
    EXPECT_EQ(graph.get_neighbors(0), (std::vector<size_t>{1}));
}

TEST(AdjacenceMatrixWeightedGraph, ReadsWeights) {
    const AdjacenceMatrixWeightedGraph graph(LINE);
    EXPECT_DOUBLE_EQ(graph.get_weight(0, 1), 2.5);
    EXPECT_THROW(graph.get_weight(1, 0), std::invalid_argument);
}

TEST(AdjacenceMatrixWeightedGraph, SetWeightAddsChangesAndRemoves) {
    AdjacenceMatrixWeightedGraph graph(LINE);
    graph.set_weight(2, 0, 1.5);
    EXPECT_DOUBLE_EQ(graph.get_weight(2, 0), 1.5);
    graph.set_weight(0, 1, 3);
    EXPECT_DOUBLE_EQ(graph.get_weight(0, 1), 3);
    graph.set_weight(0, 1, 0);
    EXPECT_FALSE(graph.edge_exists(0, 1));
    EXPECT_THROW(graph.set_weight(0, 1, -1), std::invalid_argument);
}

TEST(AdjacenceMatrixWeightedGraph, RefusesBadMatrices) {
    std::vector<std::vector<double>> negative = {{0, -1}, {0, 0}};
    std::vector<std::vector<double>> ragged = {{0, 1}, {0}};
    EXPECT_THROW(AdjacenceMatrixWeightedGraph graph(negative), std::invalid_argument);
    EXPECT_THROW(AdjacenceMatrixWeightedGraph graph(ragged), std::invalid_argument);
}

TEST(WeightedGraph, PathWeightSumsTheEdges) {
    const AdjacenceMatrixWeightedGraph graph(LINE);
    EXPECT_DOUBLE_EQ(graph.path_weight({0, 1, 2}), 6.5);
    EXPECT_DOUBLE_EQ(graph.path_weight({1}), 0);
    EXPECT_DOUBLE_EQ(graph.path_weight({}), 0);
    EXPECT_THROW(graph.path_weight({2, 1}), std::invalid_argument);
}
