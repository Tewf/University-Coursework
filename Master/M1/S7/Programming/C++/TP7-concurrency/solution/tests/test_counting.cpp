#include <gtest/gtest.h>

#include <stdexcept>

#include "counting.hpp"

// Only totals are asserted: which thread ran when differs on every run, the
// final count of a protected counter never does.

TEST(Counting, MutexLosesNoIncrement) {
    EXPECT_EQ(count_with_mutex(5, 200000), 1000000);
}

TEST(Counting, AtomicLosesNoIncrement) {
    EXPECT_EQ(count_atomic(5, 200000), 1000000);
}

TEST(Counting, UnprotectedNeverExceedsTheTotal) {
    // Lost updates can only make it smaller; how much smaller is not
    // predictable, so that is all a test may say about it.
    int x = count_unprotected(5, 200000);
    EXPECT_GT(x, 0);
    EXPECT_LE(x, 1000000);
}

TEST(Counting, OneThreadNeedsNoProtection) {
    EXPECT_EQ(count_unprotected(1, 12345), 12345);
}

TEST(Counting, ZeroThreadsCountZero) {
    EXPECT_EQ(count_with_mutex(0, 1000), 0);
    EXPECT_EQ(count_atomic(3, 0), 0);
}

TEST(Counting, RefusesBadCounts) {
    EXPECT_THROW(count_atomic(-1, 10), std::invalid_argument);
    EXPECT_THROW(count_with_mutex(4, -1), std::invalid_argument);
    EXPECT_THROW(count_unprotected(3, 1000000000), std::invalid_argument);
}
