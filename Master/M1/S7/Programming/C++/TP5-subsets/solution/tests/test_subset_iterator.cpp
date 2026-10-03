#include <gtest/gtest.h>

#include <algorithm>
#include <iterator>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

#include "subset.hpp"

using subset::Subset;
using subset::SubsetIterator;

// Checked by the compiler: the standard library itself agrees that this is an
// input iterator (C++20 concept), so the STL algorithms accept it.
static_assert(std::input_iterator<SubsetIterator>);

namespace {
// Every subset of size k of {0..n-1}, printed, in the order the iterator gives.
std::vector<std::string> all_subsets(size_t n, size_t k) {
    std::vector<std::string> printed;
    for (SubsetIterator it(n, k); it != SubsetIterator::end(); ++it) {
        std::ostringstream out;
        out << *it;
        printed.push_back(out.str());
    }
    return printed;
}

// How many subsets of size k the iterator gives for {0..n-1}.
size_t count_subsets(size_t n, size_t k) {
    size_t count = 0;
    for (SubsetIterator it(n, k); it != SubsetIterator::end(); ++it) {
        count = count + 1;
    }
    return count;
}
}  // namespace

// The handout's table for n = 5, k = 3, from 00111 to 11100, read as sets.
TEST(SubsetIterator, MatchesTheHandoutSequence) {
    const std::vector<std::string> expected = {
        "{0,1,2}", "{0,1,3}", "{0,2,3}", "{1,2,3}", "{0,1,4}",
        "{0,2,4}", "{1,2,4}", "{0,3,4}", "{1,3,4}", "{2,3,4}",
    };
    EXPECT_EQ(all_subsets(5, 3), expected);
}

// The count is the binomial coefficient "n choose k".
TEST(SubsetIterator, GivesEverySubsetOnce) {
    EXPECT_EQ(count_subsets(5, 3), 10u);
    EXPECT_EQ(count_subsets(10, 5), 252u);
    EXPECT_EQ(count_subsets(20, 10), 184756u);
}

// The edges where the shift by 64 and the carry out of 64 bits would bite.
TEST(SubsetIterator, EdgesOfTheSixtyFourBits) {
    EXPECT_EQ(count_subsets(64, 64), 1u);
    EXPECT_EQ(count_subsets(64, 63), 64u);
    EXPECT_EQ(count_subsets(64, 1), 64u);
    EXPECT_EQ(count_subsets(64, 2), 2016u);
}

// k == 0 has one subset, the empty one; Gosper's hack would divide by zero there.
TEST(SubsetIterator, SizeZeroGivesOnlyTheEmptySet) {
    EXPECT_EQ(all_subsets(5, 0), std::vector<std::string>{"{}"});
    EXPECT_EQ(all_subsets(0, 0), std::vector<std::string>{"{}"});
}

TEST(SubsetIterator, RefusesImpossibleSizes) {
    EXPECT_THROW(SubsetIterator(5, 6), std::invalid_argument);
    EXPECT_THROW(SubsetIterator(65, 1), std::invalid_argument);
}

TEST(SubsetIterator, PostfixReturnsTheOldPosition) {
    SubsetIterator it(5, 3);
    SubsetIterator old = it++;
    EXPECT_TRUE(old == SubsetIterator(5, 3));
    EXPECT_TRUE(it != old);
    EXPECT_TRUE(it->contains(3));  // {0,1,3}
}

TEST(SubsetIterator, EndSentinelsAreEqual) {
    EXPECT_TRUE(SubsetIterator::end() == SubsetIterator::end());
    EXPECT_FALSE(SubsetIterator(3, 1) == SubsetIterator::end());
}

TEST(SubsetIterator, WorksWithStlAlgorithms) {
    size_t containing_zero = 0;
    std::for_each(SubsetIterator(6, 3), SubsetIterator::end(), [&](const Subset& s) {
        if (s.contains(0)) {
            containing_zero = containing_zero + 1;
        }
    });
    EXPECT_EQ(containing_zero, 10u);  // the subsets {0} + 2 of the other 5
    EXPECT_EQ(std::distance(SubsetIterator(6, 3), SubsetIterator::end()), 20);
}
