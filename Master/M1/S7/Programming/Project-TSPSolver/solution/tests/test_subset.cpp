// Subset as a bit string, and the iterator over the subsets of one size.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Subset.h"

using subset::Subset;
using subset::SubsetIterator;

TEST(Subset, AddsRemovesAndCounts) {
    Subset subset(0, 6);
    EXPECT_EQ(subset.size(), 0u);
    subset.add(3);
    subset.add(5);
    EXPECT_TRUE(subset.contains(3));
    EXPECT_FALSE(subset.contains(4));
    EXPECT_EQ(subset.size(), 2u);
    subset.minus(3);
    EXPECT_EQ(subset.size(), 1u);
    EXPECT_EQ(subset.bits(), 1ull << 5);
}

TEST(Subset, ProperSubsetsHaveSmallerBits) {
    Subset subset(6, 6);
    subset.minus(2);
    for (size_t element = 0; element < 6; element++) {
        if (subset.contains(element)) {
            Subset smaller = subset;
            smaller.minus(element);
            EXPECT_LT(smaller.bits(), subset.bits());
        }
    }
}

TEST(SubsetIterator, WalksEverySubsetOfAGivenSize) {
    int count = 0;
    for (SubsetIterator it(5, 3); it != SubsetIterator::end(); ++it) {
        EXPECT_EQ(it->size(), 3u);
        count++;
    }
    EXPECT_EQ(count, 10); // C(5, 3)
}
