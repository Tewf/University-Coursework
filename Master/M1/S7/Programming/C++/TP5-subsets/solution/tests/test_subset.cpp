#include <gtest/gtest.h>

#include <sstream>
#include <stdexcept>
#include <string>

#include "subset.hpp"

using subset::Subset;

namespace {
// What operator<< prints for s, as a string we can compare.
std::string printed(const Subset& s) {
    std::ostringstream out;
    out << s;
    return out.str();
}
}  // namespace

TEST(Subset, DefaultIsEmptyAndAcceptsNothing) {
    const Subset s;
    EXPECT_EQ(printed(s), "{}");
    EXPECT_THROW(s.contains(0), std::out_of_range);
}

TEST(Subset, FirstKElements) {
    EXPECT_EQ(printed(Subset(3, 5)), "{0,1,2}");
    EXPECT_EQ(printed(Subset(0, 5)), "{}");
    EXPECT_EQ(printed(Subset(0, 0)), "{}");
}

TEST(Subset, RefusesKBiggerThanN) {
    EXPECT_THROW(Subset(6, 5), std::invalid_argument);
}

TEST(Subset, RefusesMoreThan64Elements) {
    EXPECT_THROW(Subset(0, 65), std::invalid_argument);
    EXPECT_NO_THROW(Subset(0, 64));
}

// The k == 64 case the constructor writes apart: (1ULL << 64) - 1 would be 0.
TEST(Subset, AllSixtyFourElements) {
    const Subset full(64, 64);
    EXPECT_TRUE(full.contains(0));
    EXPECT_TRUE(full.contains(63));
    EXPECT_TRUE(full.contains(Subset(64, 64)));
}

// The handout's example: the bits 01001 print as {0,3}.
TEST(Subset, PrintsTheHandoutExample) {
    Subset s(0, 5);
    s.add(0);
    s.add(3);
    EXPECT_EQ(printed(s), "{0,3}");
}

TEST(Subset, ContainsAddMinusOneElement) {
    Subset s(2, 5);  // {0,1}
    EXPECT_TRUE(s.contains(1));
    EXPECT_FALSE(s.contains(4));
    s.add(4);
    s.add(4);  // twice changes nothing
    EXPECT_EQ(printed(s), "{0,1,4}");
    s.minus(0);
    s.minus(0);
    EXPECT_EQ(printed(s), "{1,4}");
}

TEST(Subset, OneElementOperationsRefuseOutOfRange) {
    Subset s(2, 5);
    EXPECT_THROW(s.contains(5), std::out_of_range);
    EXPECT_THROW(s.add(5), std::out_of_range);
    EXPECT_THROW(s.minus(64), std::out_of_range);
    EXPECT_EQ(printed(s), "{0,1}");  // a refused call changed nothing
}

TEST(Subset, ContainsAnotherSubset) {
    const Subset big(4, 6);    // {0,1,2,3}
    const Subset small(2, 6);  // {0,1}
    EXPECT_TRUE(big.contains(small));
    EXPECT_FALSE(small.contains(big));
    EXPECT_TRUE(big.contains(Subset(0, 6)));  // the empty set is in every set
    EXPECT_TRUE(big.contains(big));
}

TEST(Subset, UnionAndDifference) {
    Subset a(2, 6);  // {0,1}
    Subset b(0, 6);
    b.add(1);
    b.add(5);        // {1,5}
    a.add(b);
    EXPECT_EQ(printed(a), "{0,1,5}");
    a.minus(Subset(2, 6));
    EXPECT_EQ(printed(a), "{5}");
}

TEST(Subset, SubsetOperationsRefuseDifferentSets) {
    Subset a(2, 5);
    const Subset b(2, 6);
    EXPECT_THROW(a.contains(b), std::invalid_argument);
    EXPECT_THROW(a.add(b), std::invalid_argument);
    EXPECT_THROW(a.minus(b), std::invalid_argument);
    EXPECT_EQ(printed(a), "{0,1}");
}
