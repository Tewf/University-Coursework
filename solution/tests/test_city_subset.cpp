#include <gtest/gtest.h>

#include "DataStructures/CitySubset.h"

TEST(CitySubset, AddsRemovesAndCounts) {
    CitySubset subset;
    EXPECT_TRUE(subset.isEmpty());
    subset = subset.with(3).with(5);
    EXPECT_TRUE(subset.contains(3));
    EXPECT_FALSE(subset.contains(4));
    EXPECT_EQ(subset.size(), 2);
    EXPECT_EQ(subset.without(3).size(), 1);
    EXPECT_EQ(subset.with(3), subset);
}

TEST(CitySubset, AllCitiesHasEveryCityAndNoOther) {
    const CitySubset all = CitySubset::allCities(5);
    EXPECT_EQ(all.size(), 5);
    EXPECT_TRUE(all.contains(4));
    EXPECT_FALSE(all.contains(5));
    EXPECT_EQ(all.index(), 31u);
}

TEST(CitySubset, ProperSubsetsHaveSmallerIndices) {
    const CitySubset subset = CitySubset::allCities(6).without(2);
    for (int city = 0; city < 6; city++) {
        if (subset.contains(city)) {
            EXPECT_LT(subset.without(city).index(), subset.index());
        }
    }
}
