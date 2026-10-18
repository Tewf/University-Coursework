// The memory-sized limit of Held-Karp: the formula, its saturation, the bound.
// AI-assisted with Claude Code (Anthropic) on 2026-10-13. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "SolvingMethods/Exact/HeldKarp.h"

#include <cstdint>
#include <limits>

TEST(HeldKarpLimit, TableBytesFollowTheFormula) {
    EXPECT_EQ(heldKarpTableBytes(1), 0u);
    EXPECT_EQ(heldKarpTableBytes(24), (std::uint64_t{23} << 23) * heldKarpBytesPerState);
}

TEST(HeldKarpLimit, TableBytesSaturateInsteadOfOverflowing) {
    EXPECT_EQ(heldKarpTableBytes(70), std::numeric_limits<std::uint64_t>::max());
}

TEST(HeldKarpLimit, TheLimitIsTheLargestSizeThatFits) {
    EXPECT_EQ(heldKarpMaxCitiesFor(heldKarpTableBytes(20)), 20);
    EXPECT_EQ(heldKarpMaxCitiesFor(heldKarpTableBytes(20) - 1), 19);
    EXPECT_EQ(heldKarpMaxCitiesFor(0), 1);
}

TEST(HeldKarpLimit, TheLimitNeverExceedsWhatASubsetIndexes) {
    EXPECT_EQ(heldKarpMaxCitiesFor(std::numeric_limits<std::uint64_t>::max()), 65);
}

TEST(HeldKarpLimit, ThisMachineGetsAUsableLimit) {
    EXPECT_GE(heldKarpMaxCities(), 2);
    EXPECT_EQ(heldKarpMaxCities(), heldKarpMaxCities());
}
