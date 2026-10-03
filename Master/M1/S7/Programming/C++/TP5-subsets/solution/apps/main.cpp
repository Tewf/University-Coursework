// A short tour of the library: one subset and its elements, then every
// subset of a fixed size, by hand and through an STL algorithm.
#include <algorithm>
#include <iostream>

#include "subset.hpp"

int main() {
    // The handout's example: the bits 01001 are {0,3}.
    subset::Subset s(0, 5);
    s.add(0);
    s.add(3);
    std::cout << "s = " << s << '\n';
    std::cout << "elements of s:";
    for (auto it = s.begin(); it != s.end(); ++it) {
        std::cout << ' ' << *it;
    }
    std::cout << '\n';

    std::cout << "subsets of size 3 of {0..4}:\n";
    for (subset::SubsetIterator it(5, 3); it != subset::SubsetIterator::end(); ++it) {
        std::cout << "  " << *it << '\n';
    }

    size_t count = 0;
    std::for_each(subset::SubsetIterator(20, 10), subset::SubsetIterator::end(),
                  [&count](const subset::Subset&) { count = count + 1; });
    std::cout << "subsets of size 10 of {0..19}, counted with std::for_each: " << count << '\n';
    return 0;
}
