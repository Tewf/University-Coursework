// human-written, ai-augmented (dalia d2) with claude fable 5.1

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

    if (k == MAX_SIZE) {
        bitset = ~0ULL;
    } else {
        bitset = (1ULL << k) - 1;
    }
}

Subset::~Subset() {
}

bool Subset::contains(size_t i) const {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::contains: i is not in {0, ..., n-1}");
    }
    return ((bitset >> i) & 1ULL) == 1ULL;
}

void Subset::add(size_t i) {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::add: i is not in {0, ..., n-1}");
    }
    bitset = bitset | (1ULL << i);
}

void Subset::minus(size_t i) {
    if (i >= universe_size) {
        throw std::out_of_range("Subset::minus: i is not in {0, ..., n-1}");
    }
    bitset = bitset & ~(1ULL << i);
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
    return (other.bitset & ~bitset) == 0;
}

void Subset::add(const Subset& other) {
    if (other.universe_size != universe_size) {
        throw std::invalid_argument("Subset::add: the subsets come from different sets");
    }
    bitset = bitset | other.bitset;
}

void Subset::minus(const Subset& other) {
    if (other.universe_size != universe_size) {
        throw std::invalid_argument("Subset::minus: the subsets come from different sets");
    }
    bitset = bitset & ~other.bitset; 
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

ElementsIterator::ElementsIterator() {
    bits_left = 0;
}

ElementsIterator::ElementsIterator(const Subset& s) {
    bits_left = s.bitset;
}

ElementsIterator::~ElementsIterator() {
}

size_t ElementsIterator::operator*() const {
    return std::countr_zero(bits_left);
}

ElementsIterator& ElementsIterator::operator++() {
    bits_left = bits_left & (bits_left - 1);
    return *this;
}

bool ElementsIterator::operator==(const ElementsIterator& other) const {
    return bits_left == other.bits_left;
}

bool ElementsIterator::operator!=(const ElementsIterator& other) const {
    return !(*this == other);
}

SubsetIterator::SubsetIterator(size_t n, size_t k) {
    current = Subset(k, n);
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

    if (x == 0) {
        finished = true;
        return *this;
    }

    // gosper's hack bitwise combination tracking
    unsigned long long c = x & -x;
    unsigned long long r = x + c;

    if (r == 0) {
        finished = true;
        return *this;
    }

    unsigned long long next = (((r ^ x) >> 2) / c) | r;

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
        return finished == other.finished;
    }
    return current.bitset == other.current.bitset &&
           current.universe_size == other.current.universe_size;
}

bool SubsetIterator::operator!=(const SubsetIterator& other) const {
    return !(*this == other);
}

}  // namespace subset
