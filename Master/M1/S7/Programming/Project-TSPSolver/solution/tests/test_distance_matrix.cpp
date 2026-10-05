#include <gtest/gtest.h>

#include "DataStructures/DistanceMatrix.h"

TEST(DistanceMatrix, StartsAtZeroAndCountsCities) {
    const DistanceMatrix matrix(4);
    EXPECT_EQ(matrix.cityCount(), 4);
    EXPECT_EQ(matrix.distance(2, 3), 0);
    EXPECT_EQ(matrix.lowerTriangle.size(), 10u);
}

TEST(DistanceMatrix, ReadsBothOrdersAlike) {
    DistanceMatrix matrix(3);
    matrix.setDistance(0, 2, 7);
    matrix.setDistance(2, 1, 5);
    EXPECT_EQ(matrix.distance(2, 0), 7);
    EXPECT_EQ(matrix.distance(0, 2), 7);
    EXPECT_EQ(matrix.distance(1, 2), 5);
}
