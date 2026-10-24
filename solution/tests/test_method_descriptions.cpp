// What the page shows about each method: one description per method of the
// table, in its order; trivial's costs; Held-Karp's counts and its limit; the
// time of a step on this machine, and each method's time from it.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "SolvingMethods.h"
#include "SolvingMethods/MethodDescriptions.h"

#include <string>
#include <vector>

namespace {

MethodDescription described(const std::string& name, int cityCount) {
    for (const MethodDescription& description : describeMethods(cityCount)) {
        if (description.name == name) {
            return description;
        }
    }
    ADD_FAILURE() << name << " is not described";
    return MethodDescription();
}

} // namespace

TEST(MethodDescriptions, DescribesEveryMethodOfTheTableInItsOrder) {
    std::vector<std::string> names;
    for (const MethodDescription& description : describeMethods(10)) {
        names.push_back(description.name);
    }
    EXPECT_EQ(names, solvingMethodNames());
}

TEST(MethodDescriptions, TrivialIsWrittenAndLinear) {
    const MethodDescription trivial = described("trivial", 52);
    EXPECT_TRUE(trivial.written);
    EXPECT_TRUE(trivial.fits);
    EXPECT_EQ(trivial.time, "O(n)");
    EXPECT_DOUBLE_EQ(trivial.steps, 52);
    EXPECT_EQ(trivial.fitsUpTo, 0);
}

TEST(MethodDescriptions, TimesAStepOnThisMachine) {
    // A read, an add and a compare: more than nothing, far less than a microsecond.
    EXPECT_GT(secondsPerStep(), 0);
    EXPECT_LT(secondsPerStep(), 1e-6);
    // Timed once: the second call gives the same.
    EXPECT_DOUBLE_EQ(secondsPerStep(), secondsPerStep());
}

TEST(MethodDescriptions, EachTimeIsItsStepsTimesOneStep) {
    for (const MethodDescription& description : describeMethods(20)) {
        EXPECT_DOUBLE_EQ(description.seconds, description.steps * secondsPerStep()) << description.name;
    }
    EXPECT_LT(described("trivial", 1000).seconds, 1);
}

TEST(MethodDescriptions, HeldKarpCountsItsStepsAndBytes) {
    // n = 10: (n-1)(n-2) 2^(n-3) = 9 * 8 * 128 subset steps.
    const MethodDescription heldKarp = described("held-karp", 10);
    EXPECT_DOUBLE_EQ(heldKarp.steps, 9216);
    EXPECT_DOUBLE_EQ(heldKarp.bytes, static_cast<double>(heldKarpTableBytes(10)));
    EXPECT_TRUE(heldKarp.fits);
}

TEST(MethodDescriptions, HeldKarpKnowsTheMachinesLimit) {
    EXPECT_TRUE(described("held-karp", heldKarpMaxCities()).fits);
    EXPECT_FALSE(described("held-karp", heldKarpMaxCities() + 1).fits);
    EXPECT_EQ(described("held-karp", 52).fitsUpTo, heldKarpMaxCities());
}

TEST(MethodDescriptions, WritesEveryMethodInTheJson) {
    const std::string json = methodDescriptionsJson(4);
    EXPECT_NE(json.find("\"cityCount\": 4"), std::string::npos);
    EXPECT_NE(json.find("\"seconds\": "), std::string::npos);
    EXPECT_NE(json.find("\"fitsUpTo\": "), std::string::npos);
    for (const std::string& name : solvingMethodNames()) {
        EXPECT_NE(json.find("\"name\": \"" + name + "\""), std::string::npos);
    }
}
