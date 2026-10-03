#pragma once

#include <cstddef>
#include <mutex>
#include <queue>

// Q6's bounded buffer: a first-in first-out queue of ints holding at most
// capacity() items, which refuses rather than waits. The handout's own class
// was never on hand, so this one is written from its description: it throws
// when full or empty. One addition: a mutex around the queue, because two
// threads touching a std::queue at the same moment is undefined behaviour,
// and that would hide the problem Q7 is meant to show (refusals) behind a
// different one (corrupted memory). Safe to share between threads.
class ThrowingBuffer {
public:
    // An empty buffer for at most `capacity` items.
    // Throws std::invalid_argument when capacity is 0.
    explicit ThrowingBuffer(size_t capacity);

    // Adds item at the back. Throws std::runtime_error when the buffer is full.
    void push(int item);

    // Removes and returns the front item. Throws std::runtime_error when empty.
    int pop();

    size_t size();
    size_t capacity() const;

private:
    std::queue<int> items_;
    size_t capacity_;
    std::mutex mutex_;
};
