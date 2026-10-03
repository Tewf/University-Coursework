#pragma once

#include <cstddef>
#include <memory>
#include <stdexcept>
#include <utility>

// TP3's custom vector, smart-pointer version, made generic (Q7): the same
// members and methods, with every `int` that meant "an element" now a T.
// TP3's own solution was not written yet when this TP was done, so the class
// is rebuilt here from TP3's questions rather than copied from that folder.

namespace generic {

// A growable array of T. T must be default-constructible (new slots are
// filled with T{}, which is 0 for numbers) and copy-assignable.
// Methods taking an index throw std::out_of_range when it is not below size().
template <typename T>
class Vector {
public:
    // An empty vector.
    Vector() {
        size_ = 0;
        capacity_ = 0;
    }

    // A vector of `size` elements, each T{}.
    explicit Vector(size_t size) {
        size_ = size;
        capacity_ = size;
        values_ = std::make_unique<T[]>(capacity_);
    }

    // A deep copy: the new vector owns its own array.
    Vector(const Vector& other) {
        size_ = other.size_;
        capacity_ = other.size_;
        values_ = std::make_unique<T[]>(capacity_);
        for (size_t i = 0; i < size_; i++) {
            values_[i] = other.values_[i];
        }
    }

    // Replaces this vector's contents with a deep copy of other's.
    Vector& operator=(const Vector& other) {
        if (this != &other) {
            Vector copy(other);
            values_ = std::move(copy.values_);
            size_ = copy.size_;
            capacity_ = copy.capacity_;
        }
        return *this;
    }

    size_t size() const {
        return size_;
    }

    const T& get(size_t index) const {
        check_index(index);
        return values_[index];
    }

    void set(size_t index, const T& value) {
        check_index(index);
        values_[index] = value;
    }

    // Read or write the element at index, as vector[index].
    T& operator[](size_t index) {
        check_index(index);
        return values_[index];
    }

    const T& operator[](size_t index) const {
        check_index(index);
        return values_[index];
    }

    // Appends value at the end, doubling the capacity when it is full.
    void push_back(const T& value) {
        if (size_ == capacity_) {
            grow();
        }
        values_[size_] = value;
        size_++;
    }

    // Removes the last element. Throws std::out_of_range when empty.
    void pop_back() {
        if (size_ == 0) {
            throw std::out_of_range("Vector::pop_back on an empty vector");
        }
        size_--;
    }

    // Inserts value before position index, which may equal size() (append).
    // Throws std::out_of_range when index > size().
    void insert(size_t index, const T& value) {
        if (index > size_) {
            throw std::out_of_range("Vector::insert past the end");
        }
        if (size_ == capacity_) {
            grow();
        }
        for (size_t i = size_; i > index; i--) {
            values_[i] = values_[i - 1];
        }
        values_[index] = value;
        size_++;
    }

    // Removes the element at index, shifting the later ones left.
    void erase(size_t index) {
        check_index(index);
        for (size_t i = index; i + 1 < size_; i++) {
            values_[i] = values_[i + 1];
        }
        size_--;
    }

private:
    void check_index(size_t index) const {
        if (index >= size_) {
            throw std::out_of_range("Vector: index out of range");
        }
    }

    // Moves the elements into an array twice as large (1 when empty).
    void grow() {
        size_t new_capacity = 1;
        if (capacity_ > 0) {
            new_capacity = 2 * capacity_;
        }
        std::unique_ptr<T[]> bigger = std::make_unique<T[]>(new_capacity);
        for (size_t i = 0; i < size_; i++) {
            bigger[i] = std::move(values_[i]);
        }
        values_ = std::move(bigger);
        capacity_ = new_capacity;
    }

    std::unique_ptr<T[]> values_;
    size_t size_;
    size_t capacity_;
};

} // namespace generic
