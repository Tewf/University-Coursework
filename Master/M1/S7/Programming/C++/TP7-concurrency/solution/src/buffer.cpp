#include "buffer.hpp"

#include <stdexcept>

Buffer::Buffer(size_t capacity) {
    if (capacity == 0) {
        throw std::invalid_argument("Buffer: capacity must be at least 1");
    }
    capacity_ = capacity;
}

// cv.wait(lock) needs a std::unique_lock rather than a lock_guard, because it
// unlocks the mutex while the thread sleeps and locks it again on waking.
// Each wait sits in a while loop: a thread may wake while the condition is
// still false (another thread got there first, or a spurious wake-up), and it
// must then check again and go back to sleep.

void Buffer::push(int item) {
    std::unique_lock<std::mutex> lock(mutex_);
    while (items_.size() >= capacity_) {
        not_full_.wait(lock);
    }
    items_.push(item);
    lock.unlock();
    not_empty_.notify_one();
}

int Buffer::pop() {
    std::unique_lock<std::mutex> lock(mutex_);
    while (items_.empty()) {
        not_empty_.wait(lock);
    }
    int item = items_.front();
    items_.pop();
    lock.unlock();
    not_full_.notify_one();
    return item;
}

size_t Buffer::size() {
    std::lock_guard<std::mutex> lock(mutex_);
    return items_.size();
}

size_t Buffer::capacity() const {
    return capacity_;
}
