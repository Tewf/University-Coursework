#include <gtest/gtest.h>

#include <sstream>
#include <stdexcept>
#include <string>

#include "fractions.hpp"

namespace {
// What operator<< prints for f.
std::string printed(const Fraction& f) {
    std::ostringstream out;
    out << f;
    return out.str();
}
}  // namespace

// The provided as_float divided two ints, so anything below 1 came out as 0.
TEST(FractionTest, AsFloatKeepsTheDecimals) {
    EXPECT_NEAR(Fraction(2, 3).as_float(), 0.6667, 0.001);
    EXPECT_NEAR(Fraction(7, 2).as_float(), 3.5, 0.001);
}

TEST(FractionTest, IsSimplified) {
    EXPECT_EQ(printed(Fraction(12, 6)), "2/1");
    EXPECT_TRUE(Fraction(12, 6).is_integer());
    EXPECT_FALSE(Fraction(2, 3).is_integer());
}

TEST(FractionTest, Operators) {
    const Fraction a(2, 3);
    const Fraction b(7, 5);
    EXPECT_EQ(printed(a + b), "31/15");
    EXPECT_EQ(printed(a - Fraction(2)), "-4/3");
    EXPECT_EQ(printed(a * b), "14/15");
    EXPECT_EQ(printed(a * 3), "2/1");
    EXPECT_EQ(printed(-a), "-2/3");
}

TEST(FractionTest, RefusesZeroDenominator) {
    EXPECT_THROW(Fraction(1, 0), std::runtime_error);
}
