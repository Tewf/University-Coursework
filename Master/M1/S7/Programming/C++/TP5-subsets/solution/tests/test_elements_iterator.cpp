#include <gtest/gtest.h>

#include <cstddef>
#include <vector>

#include "subset.hpp"

using subset::ElementsIterator;
using subset::Subset;

namespace {
// The elements of s in the order the iterator gives them.
std::vector<size_t> elements_of(const Subset& s) {
    std::vector<size_t> elements;
    for (auto it = s.begin(); it != s.end(); ++it) {
        elements.push_back(*it);
    }
    return elements;
}
}  // namespace

TEST(ElementsIterator, VisitsElementsInIncreasingOrder) {
    Subset s(0, 10);
    s.add(7);
    s.add(0);
    s.add(3);
    EXPECT_EQ(elements_of(s), (std::vector<size_t>{0, 3, 7}));
}

TEST(ElementsIterator, EmptySubsetStartsAtTheEnd) {
    const Subset s(0, 10);
    EXPECT_FALSE(s.begin() != s.end());
    EXPECT_TRUE(elements_of(s).empty());
}

TEST(ElementsIterator, ReachesTheLastBit) {
    Subset s(0, 64);
    s.add(63);
    EXPECT_EQ(elements_of(s), std::vector<size_t>{63});
    EXPECT_EQ(elements_of(Subset(64, 64)).size(), 64u);
}

TEST(ElementsIterator, PrefixIncrementReturnsTheMovedIterator) {
    const Subset s(3, 5);  // {0,1,2}
    auto it = s.begin();
    EXPECT_EQ(*(++it), 1u);
    EXPECT_EQ(*it, 1u);
}

TEST(ElementsIterator, WorksInARangeFor) {
    // begin() and end() are all a range-for needs.
    size_t sum = 0;
    for (size_t element : Subset(4, 8)) {
        sum += element;
    }
    EXPECT_EQ(sum, 0u + 1u + 2u + 3u);
}
