#pragma once

#include <cstddef>

namespace subset {

// A subset of the set {0, 1, ..., n-1}.
//
// It is stored as one integer used as a bit string: bit number i is 1 when i is
// in the subset, and 0 when it is not. For example the bits 01001 are the
// subset {0, 3}. The element is the bit position, so nothing else is stored.
class Subset {
public:
    // The biggest set we can handle: an unsigned long long holds 64 bits, so at
    // most 64 elements. Every size check below uses this instead of writing 64.
    static constexpr size_t MAX_SIZE = 64;

    // The empty subset of an empty set: it holds nothing and accepts nothing.
    Subset();

    // The subset {0, 1, ..., k-1} of the set {0, 1, ..., n-1}.
    // Throws std::invalid_argument if k > n, or if n > MAX_SIZE.
    Subset(size_t k, size_t n);

    ~Subset();

    // True if i is in the subset. Throws std::out_of_range if i >= n.
    bool contains(size_t i) const;

    // Puts i in the subset, or takes it out. Doing it twice changes nothing.
    // Throws std::out_of_range if i >= n.
    void add(size_t i);
    void minus(size_t i);

private:
    unsigned long long bitset;  // bit i is 1 when i is in the subset
    size_t universe_size;       // n: the elements go from 0 to n-1
};

}  // namespace subset
