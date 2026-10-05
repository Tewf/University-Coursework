#include <gtest/gtest.h>

#include "DataStructures/DistanceMatrix.h"
#include "DataStructures/Tour.h"

namespace {

// The four-city instance of the subject's figure 2: A B C D with
// AB 5, AC 8, AD 6, BC 4, BD 7, CD 3; the tour A B C D has length 18.
DistanceMatrix figureTwo() {
    DistanceMatrix matrix(4);
    matrix.setDistance(0, 1, 5);
    matrix.setDistance(0, 2, 8);
    matrix.setDistance(0, 3, 6);
    matrix.setDistance(1, 2, 4);
    matrix.setDistance(1, 3, 7);
    matrix.setDistance(2, 3, 3);
    return matrix;
}

} // namespace

TEST(Tour, LengthClosesTheTour) {
    EXPECT_EQ(tourLength(Tour{{0, 1, 2, 3}}, figureTwo()), 18);
    EXPECT_EQ(tourLength(Tour{{0, 2, 1, 3}}, figureTwo()), 8 + 4 + 7 + 6);
}

TEST(Tour, TrivialToursHaveLengthZero) {
    EXPECT_EQ(tourLength(Tour{}, figureTwo()), 0);
    EXPECT_EQ(tourLength(Tour{{2}}, figureTwo()), 0);
}

TEST(Tour, ValidityNeedsEachCityExactlyOnce) {
    EXPECT_TRUE(visitsEveryCityOnce(Tour{{3, 1, 0, 2}}, 4));
    EXPECT_FALSE(visitsEveryCityOnce(Tour{{0, 1, 2}}, 4));
    EXPECT_FALSE(visitsEveryCityOnce(Tour{{0, 1, 1, 2}}, 4));
    EXPECT_FALSE(visitsEveryCityOnce(Tour{{0, 1, 2, 4}}, 4));
}
