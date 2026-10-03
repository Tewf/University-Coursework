#include <gtest/gtest.h>

#include <string>

#include "maximum.hpp"

TEST(Max, PicksTheLargerOfTwo) {
    EXPECT_EQ(generic::max(3, 7), 7);
    EXPECT_FLOAT_EQ(generic::max(2.5f, -1.0f), 2.5f);
    EXPECT_EQ(generic::max('a', 'z'), 'z');
    EXPECT_EQ(generic::max(std::string("pear"), std::string("apple")), "pear");
}

TEST(Max, ReturnsTheFirstOnATie) {
    EXPECT_EQ(generic::max(4, 4), 4);
}

TEST(MaxInt, HandlesAnyCount) {
    EXPECT_EQ(generic::max_int(5), 5);
    EXPECT_EQ(generic::max_int(4, 9, 2, 7), 9);
    EXPECT_EQ(generic::max_int(-3, -8, -1), -1);
}

TEST(VariadicMax, HandlesAnyComparableType) {
    EXPECT_DOUBLE_EQ(generic::max(1.5), 1.5);
    EXPECT_DOUBLE_EQ(generic::max(1.5, 0.2, 8.25, 3.0), 8.25);
    EXPECT_EQ(generic::max('q', 'b', 'x'), 'x');
    EXPECT_EQ(generic::max(std::string("b"), std::string("c"), std::string("a")), "c");
}
