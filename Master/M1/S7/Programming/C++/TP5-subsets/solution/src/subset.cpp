#include "subset.hpp"

#include <stdexcept>

namespace subset {

Subset::Subset() {
    bitset = 0;
    universe_size = 0;
}

Subset::Subset(size_t k, size_t n) {
    if (n > MAX_SIZE) {
        throw std::invalid_argument("Subset: n is too big, 64 elements at most");
    }
    if (k > n) {
        throw std::invalid_argument("Subset: k is bigger than n");
    }

    universe_size = n;

    // We want the k lowest bits at 1, which is exactly the subset {0, ..., k-1}.
    // (1ULL << k) - 1 does it: for k = 3, 1ULL << 3 is 1000, minus 1 is 0111.
    //
    // The k == 64 case is written apart because shifting a 64 bit number by 64
    // is undefined behaviour in C++: the compiler may return anything, and on
    // this machine it returns 1, so (1ULL << 64) - 1 would give 0 -- the full
    // set would come out empty.
    if (k == MAX_SIZE) {
        bitset = ~0ULL;  // every bit at 1
    } else {
        bitset = (1ULL << k) - 1;
    }
}

// Nothing to clean up: a Subset is just two numbers.
Subset::~Subset() {
}

}  // namespace subset
