#include <gtest/gtest.h>

#include <chrono>
#include <stdexcept>
#include <thread>

#include "buffer.hpp"

TEST(Buffer, IsFirstInFirstOut) {
    Buffer buffer(3);
    buffer.push(1);
    buffer.push(2);
    buffer.push(3);
    EXPECT_EQ(buffer.size(), 3u);
    EXPECT_EQ(buffer.capacity(), 3u);
    EXPECT_EQ(buffer.pop(), 1);
    EXPECT_EQ(buffer.pop(), 2);
    EXPECT_EQ(buffer.pop(), 3);
}

TEST(Buffer, RefusesZeroCapacity) {
    EXPECT_THROW(Buffer(0), std::invalid_argument);
}

void push_after_a_pause(Buffer& buffer, int item) {
    std::this_thread::sleep_for(std::chrono::milliseconds(50));
    buffer.push(item);
}

void pop_after_a_pause(Buffer& buffer) {
    std::this_thread::sleep_for(std::chrono::milliseconds(50));
    buffer.pop();
}

TEST(Buffer, PopWaitsForAnItem) {
    // pop on an empty buffer must block, not throw, until another thread pushes.
    Buffer buffer(1);
    std::thread producer(push_after_a_pause, std::ref(buffer), 42);
    EXPECT_EQ(buffer.pop(), 42);
    producer.join();
}

TEST(Buffer, PushWaitsForRoom) {
    // push on a full buffer must block until another thread pops.
    Buffer buffer(1);
    buffer.push(1);
    std::thread consumer(pop_after_a_pause, std::ref(buffer));
    buffer.push(2);
    consumer.join();
    EXPECT_EQ(buffer.size(), 1u);
    EXPECT_EQ(buffer.pop(), 2);
}
