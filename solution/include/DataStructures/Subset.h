// Subsets of {0, ..., n-1} as bit strings, with an iterator over all subsets of
// a given size. Copied from our TP5 (C++/TP5-subsets/solution), which built it;
// the two methods marked "added for the solver" are the only change. The
// solvers use it for Held-Karp's sets S of visited cities.
//
// Human-written, AI-augmented (DALIA D2): TP5's code, adapted with
// Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include <cstddef>
#include <iterator>
#include <limits>
#include <ostream>

namespace subset {

// Declared here so Subset can name them as friends; defined further down.
class ElementsIterator;
class SubsetIterator;

// A subset of the set {0, 1, ..., n-1}.
//
// It is stored as one integer used as a bit string: bit number i is 1 when i is
// in the subset, and 0 when it is not. For example the bits 01001 are the
// subset {0, 3}. The element is the bit position, so nothing else is stored.
class Subset {
public:
    // The biggest set we can handle: one element per bit of the unsigned long
    // long that stores the subset. Read from the type rather than written as 64:
    // the standard guarantees at least 64 bits, whatever the machine's word size
    // (std::numeric_limits, https://en.cppreference.com/w/cpp/types/numeric_limits/digits).
    // Every size check below uses this instead of writing the number.
    static constexpr size_t MAX_SIZE = std::numeric_limits<unsigned long long>::digits;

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

    // The same three operations with a whole subset as the argument. Both
    // subsets must come from the same set {0, ..., n-1}; otherwise they throw
    // std::invalid_argument and leave this subset unchanged.
    //   contains: true if every element of other is also in this subset
    //   add:      this subset becomes the union of the two
    //   minus:    this subset loses every element of other
    bool contains(const Subset& other) const;
    void add(const Subset& other);
    void minus(const Subset& other);

    // An iterator on the smallest element, and the sentinel one past the
    // largest. They are read in increasing order: {0, 3} gives 0, then 3.
    // Changing the subset does not move an iterator that already exists: it
    // keeps walking the elements the subset had when it was created.
    ElementsIterator begin() const;
    ElementsIterator end() const;

    // Added for the solver: the number of elements, and the bit string itself,
    // which the dynamic programmes use as a table index. Every proper subset
    // has a smaller bit string, so filling a table in increasing bits() order
    // meets each sub-result before the subset that needs it.
    //   size: count the bits at 1 (std::popcount)
    //   bits: return the integer as it is
    size_t size() const;
    unsigned long long bits() const;

    // Prints the elements in increasing order, like {0,3}; the empty subset is {}.
    friend std::ostream& operator<<(std::ostream& out, const Subset& s);

    // The iterators read the bits directly.
    friend class ElementsIterator;
    friend class SubsetIterator;

private:
    unsigned long long bitset;  // bit i is 1 when i is in the subset
    size_t universe_size;       // n: the elements go from 0 to n-1
};

// Walks the elements of one Subset, smallest first:
//   for (auto it = s.begin(); it != s.end(); ++it) { size_t element = *it; }
// Get one from Subset::begin() and Subset::end() rather than building it.
class ElementsIterator {
public:
    // The end sentinel: no element left to read.
    ElementsIterator();

    // An iterator on the smallest element of s, or the end sentinel if s is empty.
    explicit ElementsIterator(const Subset& s);

    ~ElementsIterator();

    // The element the iterator is on. Only call it when the iterator is not
    // the end sentinel: there is no element there to return.
    size_t operator*() const;

    // Moves to the next bigger element, or to the end sentinel after the last one.
    ElementsIterator& operator++();

    // Equal when both have the same elements left to visit: two end sentinels
    // are equal. Only compare iterators taken from the same subset.
    bool operator==(const ElementsIterator& other) const;
    bool operator!=(const ElementsIterator& other) const;

private:
    unsigned long long bits_left;  // the elements not visited yet, current one included
};

// Walks every subset of size k of the set {0, 1, ..., n-1}, in the increasing
// order of their bit strings (for n = 5, k = 3: 00111, 01011, 01101, ...):
//   for (SubsetIterator it(n, k); it != SubsetIterator::end(); ++it) { Subset s = *it; }
//
// Careful: the arguments are (n, k) here, as in TP5's handout's example, while
// the Subset constructor takes (k, n). Both are size_t, so swapping them is
// not a compile error.
//
// It is an STL input iterator, so it also works with the standard algorithms:
//   std::for_each(SubsetIterator(n, k), SubsetIterator::end(), function);
class SubsetIterator {
public:
    // The five names the STL algorithms look for (std::iterator_traits).
    // reference and pointer are const: the subset belongs to the iterator,
    // and changing it from outside would break the walk.
    using value_type = Subset;
    using difference_type = std::ptrdiff_t;
    using pointer = const Subset*;
    using reference = const Subset&;
    using iterator_category = std::input_iterator_tag;

    // An iterator on the first subset of size k, {0, 1, ..., k-1}.
    // Throws std::invalid_argument if k > n, or if n > Subset::MAX_SIZE.
    SubsetIterator(size_t n, size_t k);

    ~SubsetIterator();

    // The end sentinel: what an iterator becomes after the last subset.
    static SubsetIterator end();

    // The current subset. Only call them when the iterator is not the end sentinel.
    reference operator*() const;
    pointer operator->() const;

    // Moves to the next subset of size k, or to the end sentinel after the last one.
    // The prefix form returns the moved iterator, the postfix one a copy from before.
    SubsetIterator& operator++();
    SubsetIterator operator++(int);

    // Equal when both are the end sentinel, or both are on the same subset.
    bool operator==(const SubsetIterator& other) const;
    bool operator!=(const SubsetIterator& other) const;

private:
    // Only used by end(): an iterator that is already finished.
    SubsetIterator();

    Subset current;  // the subset the iterator is on
    bool finished;   // true once we went past the last subset: then current means nothing
};

}  // namespace subset
