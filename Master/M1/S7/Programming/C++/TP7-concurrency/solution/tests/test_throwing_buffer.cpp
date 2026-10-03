#include <gtest/gtest.h>

#include <stdexcept>

#include "throwing_buffer.hpp"

TEST(ThrowingBuffer, IsFirstInFirstOut) {
    ThrowingBuffer buffer(3);
    buffer.push(1);
    buffer.push(2);
    EXPECT_EQ(buffer.size(), 2u);
    EXPECT_EQ(buffer.pop(), 1);
    EXPECT_EQ(buffer.pop(), 2);
}

TEST(ThrowingBuffer, ThrowsWhenFullOrEmpty) {
    ThrowingBuffer buffer(1);
    EXPECT_THROW(buffer.pop(), std::runtime_error);
    buffer.push(7);
    EXPECT_THROW(buffer.push(8), std::runtime_error);
    EXPECT_EQ(buffer.pop(), 7);
}

TEST(ThrowingBuffer, RefusesZeroCapacity) {
    EXPECT_THROW(ThrowingBuffer(0), std::invalid_argument);
}
