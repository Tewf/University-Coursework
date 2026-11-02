// The random method: the examples and properties of its header.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "SolvingMethods/Heuristics/RandomTour.h"

#include <set>
#include <stdexcept>
#include <vector>

TEST(RandomTour, HandlesTheEmptyAndOneCityInstances) {
    EXPECT_TRUE(solveRandom(CompleteMatrixGraph(0)).order().empty());
    EXPECT_EQ(solveRandom(CompleteMatrixGraph(1)).order(), (std::vector<int>{0}));
}

TEST(RandomTour, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(3);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveRandom(graph), std::invalid_argument);
}

TEST(RandomTour, VisitsEveryCityOnceFromCityZero) {
    const CompleteMatrixGraph graph(30);
    for (unsigned int seed = 0; seed < 20; seed++) {
        const Tour tour = randomTour(graph, seed);
        EXPECT_TRUE(tour.visitsEveryCityOnce(30)) << "seed " << seed;
        EXPECT_EQ(tour.order()[0], 0) << "seed " << seed;
    }
}

TEST(RandomTour, TheSameSeedGivesTheSameTour) {
    const CompleteMatrixGraph graph(30);
    EXPECT_EQ(randomTour(graph, 7).order(), randomTour(graph, 7).order());
    EXPECT_EQ(solveRandom(graph).order(), randomTour(graph, randomTourSeed).order());
}

TEST(RandomTour, DifferentSeedsReachDifferentTours) {
    // On 4 cities there are 6 tours from city 0; 50 seeds reach several of them.
    const CompleteMatrixGraph graph(4);
    std::set<std::vector<int>> seen;
    for (unsigned int seed = 0; seed < 50; seed++) {
        seen.insert(randomTour(graph, seed).order());
    }
    EXPECT_GT(seen.size(), 1u);
}

TEST(RandomTour, IsNeverBelowTheOptimum) {
    const CompleteMatrixGraph graph = fiveGridCities();
    for (unsigned int seed = 0; seed < 20; seed++) {
        EXPECT_GE(randomTour(graph, seed).length(graph), fiveGridCitiesOptimum) << "seed " << seed;
    }
}
