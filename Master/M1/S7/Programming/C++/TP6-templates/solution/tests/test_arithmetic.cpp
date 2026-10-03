#include <gtest/gtest.h>

#include <stdexcept>
#include <string>
#include <vector>

#include "arithmetic.hpp"

TEST(Add, WorksForSeveralTypes) {
    EXPECT_EQ(generic::add(2, 3), 5);
    EXPECT_DOUBLE_EQ(generic::add(0.5, 0.25), 0.75);
    EXPECT_EQ(generic::add(std::string("tem"), std::string("plate")), "template");
}

TEST(Add, AddsIntVectorsElementWise) {
    std::vector<int> sum = generic::add(std::vector<int>{1, 2, 3}, std::vector<int>{10, 20, 30});
    EXPECT_EQ(sum, (std::vector<int>{11, 22, 33}));
    EXPECT_TRUE(generic::add(std::vector<int>{}, std::vector<int>{}).empty());
}

TEST(Add, RefusesVectorsOfDifferentSizes) {
    EXPECT_THROW(generic::add(std::vector<int>{1, 2}, std::vector<int>{1}),
                 std::invalid_argument);
}

TEST(Average, KeepsTheFractionForInts) {
    EXPECT_DOUBLE_EQ(generic::average(std::vector<int>{1, 2}), 1.5);
    EXPECT_DOUBLE_EQ(generic::average(std::vector<double>{1.5, 2.5, 3.5}), 2.5);
    EXPECT_DOUBLE_EQ(generic::average(std::vector<float>{4.0f}), 4.0);
}

TEST(Average, RefusesAnEmptyVector) {
    EXPECT_THROW(generic::average(std::vector<int>{}), std::invalid_argument);
}
