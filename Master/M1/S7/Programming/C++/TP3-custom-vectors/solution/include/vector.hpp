#pragma once

#include <cstddef>
#include <memory>

// A growable array of int: a hand-made std::vector<int>.
//
// The elements live in an array owned by a std::unique_ptr, so the array is
// freed automatically when the Vector is destroyed: no destructor is written.
// The array has `capacity()` slots of which the first `size()` are in use;
// when a push_back or an insert finds it full, it is doubled.
class Vector {
public:
    // An empty vector: size 0, capacity 0, nothing allocated.
    Vector();

    // A vector of `size` elements, all equal to 0. Its capacity is `size`.
    explicit Vector(size_t size);

    // A deep copy of `other`: a new array holding the same elements, so changing
    // one vector afterwards never changes the other. Same size and capacity.
    Vector(const Vector& other);

    // Makes this vector a deep copy of `other`, freeing the array it held.
    // `v = v;` leaves v unchanged. Returns *this, so `a = b = c;` works.
    Vector& operator=(const Vector& other);

    // The element at `index`. Throws std::out_of_range if index >= size().
    int get(size_t index) const;

    // Replaces the element at `index` by `value`.
    // Throws std::out_of_range if index >= size().
    void set(size_t index, int value);

    // The element at `index`, as a reference: `v[k] = 3;` writes into the vector.
    // Throws std::out_of_range if index >= size(), like get and set.
    int& operator[](size_t index);

    // The same for a const Vector, which can only be read: returns a copy.
    int operator[](size_t index) const;

    // The number of elements.
    size_t size() const;

    // The number of slots allocated; always >= size().
    size_t capacity() const;

    // Adds `element` after the last one. Doubles the capacity first when the
    // array is full, so a long run of push_back costs O(1) per call on average.
    void push_back(int element);

    // Removes the last element. The capacity does not shrink.
    // Throws std::out_of_range if the vector is empty.
    void pop_back();

    // Puts `element` at position `index`, shifting the elements from `index`
    // onwards one place to the right. index == size() appends at the end.
    // Throws std::out_of_range if index > size().
    void insert(size_t index, int element);

    // Removes the element at `index`, shifting the ones after it one place to
    // the left. Throws std::out_of_range if index >= size().
    void remove(size_t index);

private:
    // Moves the elements into a new array of twice the capacity (1 when the
    // capacity is 0), which then replaces the old one.
    void resize();

    std::unique_ptr<int[]> _values;  // the array; empty (nullptr) when capacity is 0
    size_t _size;                    // number of elements in use
    size_t _capacity;                // number of slots allocated
};
