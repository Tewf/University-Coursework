// bitmask-based subset utility for mapping integer sets inside 64-bit strings.
// human-written, ai-augmented (dalia d2).

#pragma once

#include <cstddef>
#include <iterator>
#include <limits>
#include <ostream>

namespace subset {

class ElementsIterator;
class SubsetIterator;

class Subset {
public:
    // maximum capacity bounded by the physical bit-width of an unsigned long long register
    static constexpr size_t MAX_SIZE = std::numeric_limits<unsigned long long>::digits;

    // initializes an empty subset tracking an empty universe space
    Subset();

    // initializes the baseline contiguous subset {0, ..., k-1} bounded inside universe size n; throws std::invalid_argument if invalid
    Subset(size_t k, size_t n);

    ~Subset();

    // returns true if element i is flipped to 1 inside the bitmask; throws std::out_of_range if out of bounds
    bool contains(size_t i) const;

    // explicitly inserts or removes element i from the underlying bitmask integer; throws std::out_of_range if out of bounds
    void add(size_t i);
    void minus(size_t i);

    // standard bitwise set operations evaluating membership checks, unions, and differences against an external subset
    bool contains(const Subset& other) const;
    void add(const Subset& other);
    void minus(const Subset& other);

    // standard stl-compliant iteration hooks to traverse active bits in increasing sequence order
    ElementsIterator begin() const;
    ElementsIterator end() const;

    // returns total set bits via hardware popcount, and the raw underlying integer value for table lookups
    size_t size() const;
    unsigned long long bits() const;

    // prints the elements formatted inside curly braces, e.g., {0,3}
    friend std::ostream& operator<<(std::ostream& out, const Subset& s);

    friend class ElementsIterator;
    friend class SubsetIterator;

private:
    unsigned long long bitset;  
    size_t universe_size;       
};

// structural iterator to scan active set elements from smallest bit index to largest
class ElementsIterator {
public:
    // initializes a trailing sentinel marker indicating iteration bounds are completed
    ElementsIterator();

    // initializes an iterator pointing to the lowest active bit of the target subset
    explicit ElementsIterator(const Subset& s);

    ~ElementsIterator();

    // returns the numeric index position of the current active bit slot
    size_t operator*() const;

    // jumps directly to the next active bit slot by clearing the lowest set bit position
    ElementsIterator& operator++();

    bool operator==(const ElementsIterator& other) const;
    bool operator!=(const ElementsIterator& other) const;

private:
    unsigned long long bits_left;  
};

// combinations generator to loop through all unique size-k sub-selections within a universe of size n
class SubsetIterator {
public:
    // explicit trait definitions ensuring compliance with standard stl algorithm utilities
    using value_type = Subset;
    using difference_type = std::ptrdiff_t;
    using pointer = const Subset*;
    using reference = const Subset&;
    using iterator_category = std::input_iterator_tag;

    // generates an iterator sitting at the initial bit combination lexicographically
    SubsetIterator(size_t n, size_t k);

    ~SubsetIterator();

    // returns the trailing loop boundary marker indicating all combinations have been visited
    static SubsetIterator end();

    reference operator*() const;
    pointer operator->() const;

    // shifts the active register to the next sequential k-sized combination using integer bit-manipulation steps
    SubsetIterator& operator++();
    SubsetIterator operator++(int);

    bool operator==(const SubsetIterator& other) const;
    bool operator!=(const SubsetIterator& other) const;

private:
    SubsetIterator();

    Subset current;  
    bool finished;   
};

}  // namespace subset
