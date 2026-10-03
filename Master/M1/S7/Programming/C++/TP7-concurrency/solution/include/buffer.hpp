#pragma once

#include <condition_variable>
#include <cstddef>
#include <mutex>
#include <queue>

// Q8's bounded buffer, a monitor: a first-in first-out queue of ints holding
// at most capacity() items, where a full buffer makes push wait for room and
// an empty one makes pop wait for an item, instead of throwing. Safe to share
// between any number of producer and consumer threads.
class Buffer {
public:
    // An empty buffer for at most `capacity` items.
    // Throws std::invalid_argument when capacity is 0.
    explicit Buffer(size_t capacity);

    // Adds item at the back, first waiting as long as the buffer is full.
    void push(int item);

    // Removes and returns the front item, first waiting as long as it is empty.
    int pop();

    size_t size();
    size_t capacity() const;

private:
    std::queue<int> items_;
    size_t capacity_;
    std::mutex mutex_;
    std::condition_variable not_full_;   // producers wait here while full
    std::condition_variable not_empty_;  // consumers wait here while empty
};
