#include <gtest/gtest.h>

#include <stdexcept>

#include "raw_vector.hpp"

TEST(RawVector, DefaultIsEmpty) {
    const RawVector vector;
    EXPECT_EQ(vector.size(), 0u);
    EXPECT_THROW(vector.get(0), std::out_of_range);
}

TEST(RawVector, StartsFilledWithZeros) {
    const RawVector vector(10);
    EXPECT_EQ(vector.size(), 10u);
    for (size_t i = 0; i < vector.size(); i++) {
        EXPECT_EQ(vector.get(i), 0);
    }
}

TEST(RawVector, SetGetAndSubscriptAgree) {
    RawVector vector(3);
    vector.set(1, 5);
    vector[2] = 8;
    EXPECT_EQ(vector[1], 5);
    EXPECT_EQ(vector.get(2), 8);
}

TEST(RawVector, RefusesIndicesPastTheEnd) {
    RawVector vector(3);
    EXPECT_THROW(vector.get(3), std::out_of_range);
    EXPECT_THROW(vector.set(3, 1), std::out_of_range);
    EXPECT_THROW(vector[3], std::out_of_range);
}
