#include <gtest/gtest.h>

#include <string>

#include "pair.hpp"

TEST(Pair, HoldsTwoIndependentTypes) {
    generic::Pair<std::string, int> pair("Ada", 36);
    EXPECT_EQ(pair.first(), "Ada");
    EXPECT_EQ(pair.second(), 36);
}

TEST(Pair, SettersReplaceOneSide) {
    generic::Pair<int, double> pair(1, 2.5);
    pair.set_first(7);
    pair.set_second(-1.0);
    EXPECT_EQ(pair.first(), 7);
    EXPECT_DOUBLE_EQ(pair.second(), -1.0);
}
