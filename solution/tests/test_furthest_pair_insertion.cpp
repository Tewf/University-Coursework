// Our heuristic, furthest-pair insertion: the examples and properties of its header.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "SolvingMethods/Heuristics/FurthestPairInsertion.h"

#include <stdexcept>
#include <vector>

TEST(FurthestPairInsertion, HandlesInstancesOfAtMostThreeCities) {
    EXPECT_TRUE(solveFurthestPairInsertion(CompleteMatrixGraph(0)).order().empty());
    EXPECT_EQ(solveFurthestPairInsertion(CompleteMatrixGraph(1)).order(), (std::vector<int>{0}));
    EXPECT_EQ(solveFurthestPairInsertion(CompleteMatrixGraph(3)).order(), (std::vector<int>{0, 1, 2}));
}

TEST(FurthestPairInsertion, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(4);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveFurthestPairInsertion(graph), std::invalid_argument);
}

TEST(FurthestPairInsertion, FindsTheOptimumOfFigureTwo) {
    // AC (8) is the furthest pair; then B, then D.
    const CompleteMatrixGraph graph = figureTwo();
    const Tour tour = solveFurthestPairInsertion(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 2, 3}));
    EXPECT_EQ(tour.length(graph), 18);
}

TEST(FurthestPairInsertion, FindsTheOptimumOfTheGridInstance) {
    // Where greedy edge gives 18 and nearest neighbour 20.
    const CompleteMatrixGraph graph = fiveGridCities();
    const Tour tour = solveFurthestPairInsertion(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 4, 2, 3}));
    EXPECT_EQ(tour.length(graph), fiveGridCitiesOptimum);
}

TEST(FurthestPairInsertion, VisitsEveryCityOnceFromCityZero) {
    const CoordinatesGraph graph = ulysses16();
    const Tour tour = solveFurthestPairInsertion(graph);
    EXPECT_TRUE(tour.visitsEveryCityOnce(16));
    EXPECT_EQ(tour.order()[0], 0);
    EXPECT_GE(tour.length(graph), ulysses16Optimum);
}
