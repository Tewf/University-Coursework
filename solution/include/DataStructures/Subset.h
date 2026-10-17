// Subsets of {0..n-1} as bit strings, with an iterator over all subsets of size k.
// From our TP5; the two methods marked "added for the solver" are the only change.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#pragma once

#include <cstddef>
#include <iterator>
#include <limits>
#include <ostream>

namespace subset {

class ElementsIterator;
class SubsetIterator;

// A subset of {0, 1, ..., n-1}, stored as one integer used as a bit string:
// bit i is 1 when i is in the subset. 01001 is {0, 3}.
class Subset {
public:
    // One element per bit of the unsigned long long: read from the type rather
    // than written as 64, and used by every size check below.
    static constexpr size_t MAX_SIZE = std::numeric_limits<unsigned long long>::digits;

    // The empty subset of an empty set: it holds nothing and accepts nothing.
    Subset();

    // The subset {0, ..., k-1} of {0, ..., n-1}; invalid_argument if k > n or n > MAX_SIZE.
    Subset(size_t k, size_t n);

    ~Subset();

    // True if i is in the subset; out_of_range if i >= n.
    bool contains(size_t i) const;

    // Puts i in, or takes it out (twice changes nothing); out_of_range if i >= n.
    void add(size_t i);
    void minus(size_t i);

    // Same three with a whole subset: superset test, union, difference.
    // Both must come from the same {0, ..., n-1}, else invalid_argument.
    bool contains(const Subset& other) const;
    void add(const Subset& other);
    void minus(const Subset& other);

    // The elements in increasing order: {0, 3} gives 0, then 3. An iterator
    // keeps walking the elements the subset had when it was created.
    ElementsIterator begin() const;
    ElementsIterator end() const;

    // Added for the solver: the number of elements, and the bit string itself,
    // which Held-Karp uses as a table index (every proper subset has a smaller one).
    //   size: count the bits at 1 (std::popcount)
    //   bits: return the integer as it is
    size_t size() const;
    unsigned long long bits() const;

    // Prints the elements in increasing order, like {0,3}; the empty subset is {}.
    friend std::ostream& operator<<(std::ostream& out, const Subset& s);

    friend class ElementsIterator;
    friend class SubsetIterator;

private:
    unsigned long long bitset;  // bit i is 1 when i is in the subset
    size_t universe_size;       // n: the elements go from 0 to n-1
};

// Walks the elements of one Subset, smallest first; get it from Subset::begin().
class ElementsIterator {
public:
    // The end sentinel.
    ElementsIterator();

    // An iterator on the smallest element of s, or the end sentinel if s is empty.
    explicit ElementsIterator(const Subset& s);

    ~ElementsIterator();

    // The element the iterator is on; not on the end sentinel.
    size_t operator*() const;

    // Moves to the next bigger element, or to the end sentinel after the last one.
    ElementsIterator& operator++();

    // Equal when the same elements are left to visit; two end sentinels are equal.
    bool operator==(const ElementsIterator& other) const;
    bool operator!=(const ElementsIterator& other) const;

private:
    unsigned long long bits_left;  // the elements not visited yet, current one included
};

// Walks every subset of size k of {0, 1, ..., n-1} in increasing bit-string
// order (n = 5, k = 3: 00111, 01011, 01101, ...). Careful: (n, k) here as in
// TP5's handout, (k, n) in Subset's constructor, both size_t. An STL input
// iterator, so std::for_each works on it.
class SubsetIterator {
public:
    // What std::iterator_traits looks for; const, the subset belongs to the iterator.
    using value_type = Subset;
    using difference_type = std::ptrdiff_t;
    using pointer = const Subset*;
    using reference = const Subset&;
    using iterator_category = std::input_iterator_tag;

    // On the first subset of size k, {0, ..., k-1}; invalid_argument if k > n or n > MAX_SIZE.
    SubsetIterator(size_t n, size_t k);

    ~SubsetIterator();

    // The end sentinel, what an iterator becomes after the last subset.
    static SubsetIterator end();

    // The current subset; not on the end sentinel.
    reference operator*() const;
    pointer operator->() const;

    // The next subset of size k, or the end sentinel after the last one.
    SubsetIterator& operator++();
    SubsetIterator operator++(int);

    bool operator==(const SubsetIterator& other) const;
    bool operator!=(const SubsetIterator& other) const;

private:
    // only end() uses it: an iterator already finished
    SubsetIterator();

    Subset current;  // the subset the iterator is on
    bool finished;   // true once we went past the last subset: then current means nothing
};

}  // namespace subset
