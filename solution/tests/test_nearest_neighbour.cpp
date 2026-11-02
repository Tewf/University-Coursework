// The nearest-neighbour method: the examples and properties of its header.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>
#include <vector>

TEST(NearestNeighbour, HandlesTheEmptyAndOneCityInstances) {
    EXPECT_TRUE(solveNearestNeighbour(CompleteMatrixGraph(0)).order().empty());
    EXPECT_EQ(solveNearestNeighbour(CompleteMatrixGraph(1)).order(), (std::vector<int>{0}));
}

TEST(NearestNeighbour, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(3);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveNearestNeighbour(graph), std::invalid_argument);
}

TEST(NearestNeighbour, FindsTheOptimumOfFigureTwo) {
    const CompleteMatrixGraph graph = figureTwo();
    const Tour tour = solveNearestNeighbour(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 2, 3}));
    EXPECT_EQ(tour.length(graph), 18);
}

TEST(NearestNeighbour, TakesTheSmallestIndexOnATieAndMissesTheOptimum) {
    const CompleteMatrixGraph graph = fiveGridCities();
    const Tour tour = solveNearestNeighbour(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 2, 3, 4}));
    EXPECT_EQ(tour.length(graph), 20);
    EXPECT_GT(tour.length(graph), fiveGridCitiesOptimum);
}

TEST(NearestNeighbour, VisitsEveryCityOnceFromCityZero) {
    const CompleteMatrixGraph graph(30);
    const Tour tour = solveNearestNeighbour(graph);
    EXPECT_TRUE(tour.visitsEveryCityOnce(30));
    EXPECT_EQ(tour.order()[0], 0);
}
