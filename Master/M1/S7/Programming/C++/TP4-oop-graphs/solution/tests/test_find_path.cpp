#include <gtest/gtest.h>

#include <stdexcept>
#include <vector>

#include "adjacence_matrix_graph.hpp"
#include "adjacence_matrix_weighted_graph.hpp"
#include "coordinates_graph.hpp"

// True if `path` goes from start to end along edges of `graph`.
bool is_path(const Graph& graph, const std::vector<size_t>& path, size_t start, size_t end) {
    if (path.empty() || path.front() != start || path.back() != end) {
        return false;
    }
    for (size_t k = 0; k + 1 < path.size(); k++) {
        if (!graph.edge_exists(path[k], path[k + 1])) {
            return false;
        }
    }
    return true;
}

TEST(FindPath, FollowsTheDirectionOfEdges) {
    // 0 -> 1 -> 2, and 3 alone.
    const AdjacenceMatrixGraph graph({{false, true, false, false},
                                      {false, false, true, false},
                                      {false, false, false, false},
                                      {false, false, false, false}});
    EXPECT_EQ(graph.find_path(0, 2), (std::vector<size_t>{0, 1, 2}));
    EXPECT_TRUE(graph.find_path(2, 0).empty());
    EXPECT_TRUE(graph.find_path(0, 3).empty());
}

TEST(FindPath, StartEqualsEndIsAOneVertexPath) {
    const AdjacenceMatrixGraph graph({{false}});
    EXPECT_EQ(graph.find_path(0, 0), (std::vector<size_t>{0}));
}

TEST(FindPath, SurvivesCycles) {
    // 0 -> 1 -> 2 -> 0, and 2 -> 3.
    const AdjacenceMatrixGraph graph({{false, true, false, false},
                                      {false, false, true, false},
                                      {true, false, false, true},
                                      {false, false, false, false}});
    EXPECT_TRUE(is_path(graph, graph.find_path(1, 3), 1, 3));
}

TEST(FindPath, WorksOnEveryKindOfGraph) {
    const AdjacenceMatrixWeightedGraph tram({{0, 3, 0}, {3, 0, 2}, {0, 2, 0}});
    const CoordinatesGraph map({{0, 0}, {1, 0}, {5, 5}});
    std::vector<size_t> tram_path = tram.find_path(0, 2);
    EXPECT_TRUE(is_path(tram, tram_path, 0, 2));
    EXPECT_DOUBLE_EQ(tram.path_weight(tram_path), 5);
    EXPECT_TRUE(is_path(map, map.find_path(2, 1), 2, 1));
}

TEST(FindPath, RefusesUnknownVertices) {
    const AdjacenceMatrixGraph graph({{false, true}, {false, false}});
    EXPECT_THROW(graph.find_path(0, 2), std::invalid_argument);
    EXPECT_THROW(graph.find_path(5, 0), std::invalid_argument);
}
