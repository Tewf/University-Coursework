#pragma once

#include <cstddef>

// A fixed-size array of int that owns its memory through a raw pointer.
//
// This is the first version of the vector (questions 2 to 8). It is kept
// because question 13 compares its copy with the smart-pointer version:
// copying a RawVector is the compiler's member-wise copy, so the copy shares
// the original's array, and both destructors then free that same array.
// Do not copy a RawVector; use Vector (vector.hpp), which copies safely.
class RawVector {
public:
    // An empty vector: size 0, nothing allocated.
    RawVector();

    // A vector of `size` elements, all equal to 0.
    explicit RawVector(size_t size);

    // Frees the array.
    ~RawVector();

    // The element at `index`. Throws std::out_of_range if index >= size().
    int get(size_t index) const;

    // Replaces the element at `index` by `value`.
    // Throws std::out_of_range if index >= size().
    void set(size_t index, int value);

    // The element at `index`, as a reference: `v[k] = 3;` writes into the vector.
    // Throws std::out_of_range if index >= size(), like get and set.
    int& operator[](size_t index);

    // The number of elements.
    size_t size() const;

private:
    int* _values;      // the array, allocated with new[]; nullptr when empty
    size_t _size;      // number of elements in use
    size_t _capacity;  // number of slots allocated (equal to _size in this version)
};
