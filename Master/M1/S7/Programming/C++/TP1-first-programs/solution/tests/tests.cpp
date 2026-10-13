#include <gtest/gtest.h>
#include "utils.hpp"

TEST(GcdTest, BasicCases) {
    EXPECT_EQ(gcd(10, 4), 2);
    EXPECT_EQ(gcd(18, 48), 6);
    EXPECT_EQ(gcd(0, 5), 5);
    EXPECT_EQ(gcd(5, 0), 5);
    EXPECT_EQ(gcd(0, 0), 0);
}

TEST(GcdTest, PrimeNumbers) {
    EXPECT_EQ(gcd(13, 17), 1);
    EXPECT_EQ(gcd(17, 13), 1);
}

// Q7: the cases the provided file left as TODOs
TEST(GcdTest, NegativeNumbersGiveAPositiveGcd) {
    EXPECT_EQ(gcd(-4, 6), 2);
    EXPECT_EQ(gcd(4, -6), 2);
    EXPECT_EQ(gcd(-4, -6), 2);
    EXPECT_EQ(gcd(0, -5), 5);
}

TEST(GcdTest, OneAndEqualNumbers) {
    EXPECT_EQ(gcd(1, 99), 1);
    EXPECT_EQ(gcd(99, 1), 1);
    EXPECT_EQ(gcd(7, 7), 7);
    EXPECT_EQ(gcd(12, 36), 12);  // one divides the other
}

TEST(LcmTest, BasicCases) {
    EXPECT_EQ(lcm(4, 6), 12);
    EXPECT_EQ(lcm(21, 6), 42);
    EXPECT_EQ(lcm(13, 17), 221);
    EXPECT_EQ(lcm(7, 7), 7);
    EXPECT_EQ(lcm(1, 9), 9);
}

TEST(LcmTest, ZeroAndNegativeNumbers) {
    EXPECT_EQ(lcm(0, 5), 0);
    EXPECT_EQ(lcm(5, 0), 0);
    EXPECT_EQ(lcm(0, 0), 0);
    EXPECT_EQ(lcm(-4, 6), 12);
    EXPECT_EQ(lcm(-4, -6), 12);
}

TEST(LcmTest, LargeValuesThatStillFit) {
    // 60000 * 40000 overflows a 32-bit int (2.4e9 > INT_MAX), but the lcm, 120000, does not
    EXPECT_EQ(lcm(60000, 40000), 120000);
}
