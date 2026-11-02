// The three distance functions against the TSPLIB 95 specification: hand cases
// from the formulas, and GEO against the published optimum of burma14.
// Generated with Claude Code (Anthropic) on 2026-10-17 and 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "ExampleGraphs.h"

#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Tour.h"
#include "DistanceFunctions.h"

#include <stdexcept>
#include <vector>

TEST(DistanceFunctions, EuclideanRoundsToNearest) {
    EXPECT_EQ(euclideanDistance({0, 0}, {3, 4}), 5);
    EXPECT_EQ(euclideanDistance({0, 0}, {1, 1}), 1);  // 1.414 rounds down
    EXPECT_EQ(euclideanDistance({0, 0}, {2, 2}), 3);  // 2.828 rounds up
}

TEST(DistanceFunctions, PseudoEuclideanRoundsUp) {
    // r = sqrt((dx^2 + dy^2) / 10); t = nint(r), plus one when t < r
    EXPECT_EQ(pseudoEuclideanDistance({0, 0}, {3, 4}), 2);   // r = 1.58, nint 2 >= r
    EXPECT_EQ(pseudoEuclideanDistance({0, 0}, {10, 0}), 4);  // r = 3.16, nint 3 < r
}

TEST(DistanceFunctions, GeographicalReproducesBurma14) {
    // burma14.tsp: latitude and longitude as DDD.MM. The published optimal tour
    // (TSPLIB 95) has length 3323; a wrong reading of the degrees gives 30.
    const CoordinatesGraph graph = burma14();
    Tour published(burma14PublishedTour());
    EXPECT_EQ(published.length(graph), burma14Optimum);
}

TEST(DistanceFunctions, WeightTypeNamesAreResolved) {
    EXPECT_EQ(distanceFunctionForWeightType("EUC_2D"), &euclideanDistance);
    EXPECT_EQ(distanceFunctionForWeightType("GEO"), &geographicalDistance);
    EXPECT_EQ(distanceFunctionForWeightType("ATT"), &pseudoEuclideanDistance);
    EXPECT_THROW(distanceFunctionForWeightType("MAN_2D"), std::runtime_error);
}
