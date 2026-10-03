#include <gtest/gtest.h>

#include <stdexcept>
#include <vector>

#include "coordinates_graph.hpp"

// A 3-4-5 right triangle, so the distances are exact.
const std::vector<Point> TRIANGLE = {{0, 0}, {3, 0}, {3, 4}};

TEST(Point, EuclideanAndManhattanDistances) {
    EXPECT_DOUBLE_EQ(euclidean_distance({0, 0}, {3, 4}), 5);
    EXPECT_DOUBLE_EQ(manhattan_distance({0, 0}, {3, 4}), 7);
    EXPECT_DOUBLE_EQ(manhattan_distance({1, 1}, {-2, 3}), 5);
}

TEST(CompleteGraph, EveryDistinctPairIsAnEdge) {
    const CoordinatesGraph map(TRIANGLE);
    EXPECT_EQ(map.size(), 3u);
    EXPECT_EQ(map.nb_edges(), 6u);
    EXPECT_TRUE(map.edge_exists(0, 2));
    EXPECT_FALSE(map.edge_exists(1, 1));
    EXPECT_EQ(map.get_neighbors(1), (std::vector<size_t>{0, 2}));
}

TEST(CompleteGraph, EmptyAndSingleVertexHaveNoEdge) {
    EXPECT_EQ(CoordinatesGraph({}).nb_edges(), 0u);
    EXPECT_EQ(CoordinatesGraph({{1, 1}}).nb_edges(), 0u);
}

TEST(CoordinatesGraph, WeightsAreEuclideanByDefault) {
    const CoordinatesGraph map(TRIANGLE);
    EXPECT_DOUBLE_EQ(map.get_weight(0, 2), 5);
    EXPECT_DOUBLE_EQ(map.get_weight(2, 0), 5);
    EXPECT_THROW(map.get_weight(1, 1), std::invalid_argument);
    EXPECT_THROW(map.get_weight(0, 3), std::invalid_argument);
}

TEST(CoordinatesGraph, TakesAnotherMetricAsAFunctionPointer) {
    const CoordinatesGraph map(TRIANGLE, manhattan_distance);
    EXPECT_DOUBLE_EQ(map.get_weight(0, 2), 7);
    EXPECT_THROW(CoordinatesGraph(TRIANGLE, nullptr), std::invalid_argument);
}

TEST(CoordinatesGraph, IsUsableThroughEitherParentAndAsOneGraph) {
    const CoordinatesGraph map(TRIANGLE);
    const WeightedGraph& weighted = map;
    const CompleteGraph& complete = map;
    const Graph& graph = map;  // compiles only because the inheritance is virtual
    EXPECT_DOUBLE_EQ(weighted.path_weight({0, 1, 2}), 7);
    EXPECT_EQ(complete.nb_edges(), 6u);
    EXPECT_EQ(graph.size(), 3u);
}

TEST(CoordinatesGraph, GetPoint) {
    const CoordinatesGraph map(TRIANGLE);
    EXPECT_DOUBLE_EQ(map.get_point(2).y, 4);
    EXPECT_THROW(map.get_point(3), std::invalid_argument);
}
