#include <gtest/gtest.h>

#include <vector>

#include "map.hpp"

int square(int x) {
    return x * x;
}

double negate(double x) {
    return -x;
}

TEST(Map, AppliesTheFunctionToACopy) {
    std::vector<int> numbers = {1, 2, 3, 4};
    EXPECT_EQ(generic::map(square, numbers), (std::vector<int>{1, 4, 9, 16}));
    EXPECT_EQ(numbers, (std::vector<int>{1, 2, 3, 4}));
}

TEST(Map, WorksForOtherTypesAndEmptyVectors) {
    EXPECT_EQ(generic::map(negate, std::vector<double>{1.5, -2.0}),
              (std::vector<double>{-1.5, 2.0}));
    EXPECT_TRUE(generic::map(square, std::vector<int>{}).empty());
}
