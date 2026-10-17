// Implements include/DataStructures/Subset.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-06. DALIA D2, see the report.

#include "DataStructures/Subset.h"

#include <bit>
#include <stdexcept>
#include <string>

namespace subset {

Subset::Subset() {
    bitset = 0;
    universe_size = 0;
}

Subset::Subset(size_t k, size_t n) {
    if (n > MAX_SIZE) {
        throw std::invalid_argument("Subset: n is too big, " + std::to_string(MAX_SIZE) + " elements at most");
    }
    if (k > n) {
        throw std::invalid_argument("Subset: k is bigger than n");
    }

    universe_size = n;

    // We want the k lowest bits at 1, which is exactly the subset {0, ..., k-1}.
    // (1ULL << k) - 1 does it: for k = 3, 1ULL << 3 is 1000, minus 1 is 0111.
    //
    // The k == 64 case is written apart because shifting a 64 bit number by 64
    // is undefined behaviour in C++: the compiler may return anything, and in
    // practice it returned 1 here, so (1ULL << 64) - 1 would give 0 -- the full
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

bool Subset::contains(size_t i) const {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::contains: i is not in {0, ..., n-1}");
    }
    // Move bit i to position 0, then keep only that bit.
    // i < n <= 64 here, so the shift is at most 63 and always defined.
    return ((bitset >> i) & 1ULL) == 1ULL;
}

void Subset::add(size_t i) {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::add: i is not in {0, ..., n-1}");
    }
    bitset = bitset | (1ULL << i);  // set bit i to 1
}

void Subset::minus(size_t i) {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::minus: i is not in {0, ..., n-1}");
    }
    bitset = bitset & ~(1ULL << i);  // set bit i to 0, keep the others
}

size_t Subset::size() const {
    return static_cast<size_t>(std::popcount(bitset));
}

unsigned long long Subset::bits() const {
    return bitset;
}

bool Subset::contains(const Subset& other) const {
    if (other.universe_size != universe_size) {
        throw std::invalid_argument("Subset::contains: the subsets come from different sets");
    }
    // other is inside this subset when no bit of other is outside it.
    return (other.bitset & ~bitset) == 0;
}

void Subset::add(const Subset& other) {
    if (other.universe_size != universe_size) {
        throw std::invalid_argument("Subset::add: the subsets come from different sets");
    }
    bitset = bitset | other.bitset;  // union
}

void Subset::minus(const Subset& other) {
    if (other.universe_size != universe_size) {
        throw std::invalid_argument("Subset::minus: the subsets come from different sets");
    }
    bitset = bitset & ~other.bitset;  // difference
}

ElementsIterator Subset::begin() const {
    return ElementsIterator(*this);
}

ElementsIterator Subset::end() const {
    return ElementsIterator();
}

std::ostream& operator<<(std::ostream& out, const Subset& s) {
    out << "{";
    bool first = true;
    for (ElementsIterator it = s.begin(); it != s.end(); ++it) {
        if (!first) {
            out << ",";
        }
        out << *it;
        first = false;
    }
    out << "}";
    return out;
}

// ---------------------------------------------------------------- ElementsIterator

ElementsIterator::ElementsIterator() {
    bits_left = 0;
}

ElementsIterator::ElementsIterator(const Subset& s) {
    bits_left = s.bitset;
}

ElementsIterator::~ElementsIterator() {
}

size_t ElementsIterator::operator*() const {
    // The current element is the lowest bit still at 1. std::countr_zero
    // (C++20, <bit>) counts the 0 bits below it, which is exactly its position.
    return std::countr_zero(bits_left);
}

ElementsIterator& ElementsIterator::operator++() {
    // x & (x - 1) is x with its lowest 1 bit turned to 0: subtracting 1 flips
    // that bit and the 0s below it, and the & keeps only what did not flip.
    // For 01010: 01010 - 1 = 01001, and 01010 & 01001 = 01000.
    bits_left = bits_left & (bits_left - 1);
    return *this;
}

bool ElementsIterator::operator==(const ElementsIterator& other) const {
    return bits_left == other.bits_left;
}

bool ElementsIterator::operator!=(const ElementsIterator& other) const {
    return !(*this == other);
}

// ---------------------------------------------------------------- SubsetIterator

SubsetIterator::SubsetIterator(size_t n, size_t k) {
    current = Subset(k, n);  // throws for us if k > n or n > 64
    finished = false;
}

SubsetIterator::SubsetIterator() {
    finished = true;
}

SubsetIterator::~SubsetIterator() {
}

SubsetIterator SubsetIterator::end() {
    return SubsetIterator();
}

SubsetIterator::reference SubsetIterator::operator*() const {
    return current;
}

SubsetIterator::pointer SubsetIterator::operator->() const {
    return &current;
}

SubsetIterator& SubsetIterator::operator++() {
    unsigned long long x = current.bitset;

    // k == 0: the empty subset is the only one, so we are done. It has to be
    // caught here, because below c would be 0 and we would divide by it.
    if (x == 0) {
        finished = true;
        return *this;
    }

    // Gosper's hack, as TP5's handout gives it, on unsigned long long instead of
    // int so that 64 bits fit. -x on an unsigned number is well defined (it
    // wraps around), and x & -x keeps only the lowest 1 bit of x.
    unsigned long long c = x & -x;
    unsigned long long r = x + c;

    // If the block of 1s that c starts reaches bit 63, x + c carries out of the
    // 64 bits and r wraps to 0: there is no next subset in 64 bits at all.
    // Without this check the formula below would return x >> 2, a wrong subset.
    if (r == 0) {
        finished = true;
        return *this;
    }

    unsigned long long next = (((r ^ x) >> 2) / c) | r;

    // The next subset may use a bit at position n or above, which is outside
    // {0, ..., n-1}: then x was the last one. We test it with next >> n, but
    // only when n < 64: shifting by 64 is undefined (the same trap as in the
    // constructor), and with n == 64 every bit is inside the set anyway.
    size_t n = current.universe_size;
    if (n < Subset::MAX_SIZE && (next >> n) != 0) {
        finished = true;
        return *this;
    }

    current.bitset = next;
    return *this;
}

SubsetIterator SubsetIterator::operator++(int) {
    SubsetIterator before = *this;
    ++(*this);
    return before;
}

bool SubsetIterator::operator==(const SubsetIterator& other) const {
    if (finished || other.finished) {
        return finished == other.finished;  // equal only if both are finished
    }
    return current.bitset == other.current.bitset &&
           current.universe_size == other.current.universe_size;
}

bool SubsetIterator::operator!=(const SubsetIterator& other) const {
    return !(*this == other);
}

}  // namespace subset
