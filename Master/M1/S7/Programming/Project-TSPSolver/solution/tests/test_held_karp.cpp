// Held-Karp: the memory-sized limit (the formula, its saturation, the bound), then
// the examples of its header and the published optima of burma14 and ulysses16.
// Generated with Claude Code (Anthropic) on 2026-10-13 and 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "SolvingMethods/Exact/HeldKarp.h"

#include <cstdint>
#include <limits>
#include <stdexcept>
#include <vector>

TEST(HeldKarpLimit, TableBytesFollowTheFormula) {
    EXPECT_EQ(heldKarpTableBytes(1), 0u);
    EXPECT_EQ(heldKarpTableBytes(24), (std::uint64_t{23} << 23) * heldKarpBytesPerState);
}

TEST(HeldKarpLimit, TableBytesSaturateInsteadOfOverflowing) {
    EXPECT_EQ(heldKarpTableBytes(70), std::numeric_limits<std::uint64_t>::max());
}

TEST(HeldKarpLimit, TheLimitIsTheLargestSizeThatFits) {
    EXPECT_EQ(heldKarpMaxCitiesFor(heldKarpTableBytes(20)), 20);
    EXPECT_EQ(heldKarpMaxCitiesFor(heldKarpTableBytes(20) - 1), 19);
    EXPECT_EQ(heldKarpMaxCitiesFor(0), 1);
}

TEST(HeldKarpLimit, TheLimitNeverExceedsWhatASubsetIndexes) {
    EXPECT_EQ(heldKarpMaxCitiesFor(std::numeric_limits<std::uint64_t>::max()), 65);
}

TEST(HeldKarpLimit, ThisMachineGetsAUsableLimit) {
    EXPECT_GE(heldKarpMaxCities(), 2);
    EXPECT_EQ(heldKarpMaxCities(), heldKarpMaxCities());
}

TEST(HeldKarp, HandlesTheEmptyAndOneCityInstances) {
    EXPECT_TRUE(solveHeldKarp(CompleteMatrixGraph(0)).order().empty());
    EXPECT_EQ(solveHeldKarp(CompleteMatrixGraph(1)).order(), (std::vector<int>{0}));
}

TEST(HeldKarp, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(3);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveHeldKarp(graph), std::invalid_argument);
}

TEST(HeldKarp, RefusesAnInstanceAboveTheMachinesLimit) {
    EXPECT_THROW(solveHeldKarp(CompleteMatrixGraph(heldKarpMaxCities() + 1)), std::invalid_argument);
}

TEST(HeldKarp, FindsTheSubjectsOptimumOnFigureTwo) {
    const CompleteMatrixGraph graph = figureTwo();
    const Tour tour = solveHeldKarp(graph);
    EXPECT_TRUE(tour.visitsEveryCityOnce(4));
    EXPECT_EQ(tour.order()[0], 0);
    EXPECT_EQ(tour.length(graph), 18);
}

TEST(HeldKarp, FindsTheOptimumOfTheGridInstance) {
    const CompleteMatrixGraph graph = fiveGridCities();
    EXPECT_EQ(solveHeldKarp(graph).length(graph), fiveGridCitiesOptimum);
}

TEST(HeldKarp, ReproducesThePublishedOptima) {
    const CoordinatesGraph burma = burma14();
    EXPECT_EQ(solveHeldKarp(burma).length(burma), burma14Optimum);
    const CoordinatesGraph ulysses = ulysses16();
    EXPECT_EQ(solveHeldKarp(ulysses).length(ulysses), ulysses16Optimum);
}
