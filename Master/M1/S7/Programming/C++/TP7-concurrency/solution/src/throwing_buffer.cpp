#include "throwing_buffer.hpp"

#include <stdexcept>

ThrowingBuffer::ThrowingBuffer(size_t capacity) {
    if (capacity == 0) {
        throw std::invalid_argument("ThrowingBuffer: capacity must be at least 1");
    }
    capacity_ = capacity;
}

// std::lock_guard locks the mutex when created and unlocks it when the
// function returns, by any path, a throw included.

void ThrowingBuffer::push(int item) {
    std::lock_guard<std::mutex> lock(mutex_);
    if (items_.size() >= capacity_) {
        throw std::runtime_error("ThrowingBuffer::push: the buffer is full");
    }
    items_.push(item);
}

int ThrowingBuffer::pop() {
    std::lock_guard<std::mutex> lock(mutex_);
    if (items_.empty()) {
        throw std::runtime_error("ThrowingBuffer::pop: the buffer is empty");
    }
    int item = items_.front();
    items_.pop();
    return item;
}

size_t ThrowingBuffer::size() {
    std::lock_guard<std::mutex> lock(mutex_);
    return items_.size();
}

size_t ThrowingBuffer::capacity() const {
    return capacity_;
}
