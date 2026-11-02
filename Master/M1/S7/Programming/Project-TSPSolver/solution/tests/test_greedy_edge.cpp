// The greedy-edge method: the examples and properties of its header.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "SolvingMethods/Heuristics/GreedyEdge.h"

#include <stdexcept>
#include <vector>

TEST(GreedyEdge, HandlesInstancesOfAtMostThreeCities) {
    EXPECT_TRUE(solveGreedyEdge(CompleteMatrixGraph(0)).order().empty());
    EXPECT_EQ(solveGreedyEdge(CompleteMatrixGraph(1)).order(), (std::vector<int>{0}));
    EXPECT_EQ(solveGreedyEdge(CompleteMatrixGraph(3)).order(), (std::vector<int>{0, 1, 2}));
}

TEST(GreedyEdge, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(4);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveGreedyEdge(graph), std::invalid_argument);
}

TEST(GreedyEdge, FindsTheOptimumOfFigureTwo) {
    const CompleteMatrixGraph graph = figureTwo();
    const Tour tour = solveGreedyEdge(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 2, 3}));
    EXPECT_EQ(tour.length(graph), 18);
}

TEST(GreedyEdge, BeatsNearestNeighbourOnTheGridButMissesTheOptimum) {
    const CompleteMatrixGraph graph = fiveGridCities();
    const Tour tour = solveGreedyEdge(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 2, 1, 4, 3}));
    EXPECT_EQ(tour.length(graph), 18);
    EXPECT_GT(tour.length(graph), fiveGridCitiesOptimum);
}

TEST(GreedyEdge, VisitsEveryCityOnceFromCityZero) {
    // All weights equal: every edge ties, so the (u, v) order alone decides.
    const CompleteMatrixGraph graph(30);
    const Tour tour = solveGreedyEdge(graph);
    EXPECT_TRUE(tour.visitsEveryCityOnce(30));
    EXPECT_EQ(tour.order()[0], 0);
}
