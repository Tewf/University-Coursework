// The three distance functions against the TSPLIB 95 specification: hand cases
// from the formulas, and GEO against the published optimum of burma14.
// AI-assisted with Claude Code (Anthropic) on 2026-10-17. DALIA D2, see the report.

#include <gtest/gtest.h>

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
    const std::vector<City> cities = {
        {16.47, 96.10}, {16.47, 94.44}, {20.09, 92.54}, {22.39, 93.37}, {25.23, 97.24},
        {22.00, 96.05}, {20.47, 97.02}, {17.20, 96.29}, {16.30, 97.38}, {14.05, 98.12},
        {16.53, 97.38}, {21.52, 95.59}, {19.41, 97.13}, {20.09, 94.55}};
    CoordinatesGraph burma14(cities, geographicalDistance);
    Tour published({0, 1, 13, 2, 3, 4, 5, 11, 6, 12, 7, 10, 8, 9});
    EXPECT_EQ(published.length(burma14), 3323);
}

TEST(DistanceFunctions, WeightTypeNamesAreResolved) {
    EXPECT_EQ(distanceFunctionForWeightType("EUC_2D"), &euclideanDistance);
    EXPECT_EQ(distanceFunctionForWeightType("GEO"), &geographicalDistance);
    EXPECT_EQ(distanceFunctionForWeightType("ATT"), &pseudoEuclideanDistance);
    EXPECT_THROW(distanceFunctionForWeightType("MAN_2D"), std::runtime_error);
}
