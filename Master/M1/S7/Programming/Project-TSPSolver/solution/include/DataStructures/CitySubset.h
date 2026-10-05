// A subset of the cities as one machine word, for the solvers that
// enumerate subsets (Held-Karp and its variants).
//
// Header-only on purpose: Held-Karp calls these inside its innermost loop,
// n * 2^n times, and an inline bit operation is what makes that loop cheap.
// The cost is the 63-city ceiling of a 64-bit word, which Held-Karp's memory
// reaches long before (see SolvingMethods/Exact/HeldKarp.h).
//
// Source: the bitmask representation of subsets is the standard one for
// subset dynamic programming, e.g. Held and Karp's own formulation
// (J. SIAM 10(1), 1962) as implemented in every textbook bitmask DP.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from the
// placeholder notes of 2026-10-05.

#pragma once

#include <bit>
#include <cstddef>
#include <cstdint>

// The cities a solver has already placed, one bit per city: bit c is set when
// city c, numbered from 0, is in the subset. At most 63 cities.
struct CitySubset {
    static constexpr int maxCities = 63;

    std::uint64_t bits = 0;

    // The subset {0, 1, ..., cityCount - 1}. cityCount must be at most maxCities.
    static CitySubset allCities(int cityCount) {
        return CitySubset{(std::uint64_t{1} << cityCount) - 1};
    }

    bool isEmpty() const { return bits == 0; }

    // The number of cities in the subset.
    int size() const { return std::popcount(bits); }

    bool contains(int city) const { return (bits >> city) & 1; }

    // This subset plus `city`; unchanged if `city` is already in it.
    CitySubset with(int city) const { return CitySubset{bits | (std::uint64_t{1} << city)}; }

    // This subset minus `city`; unchanged if `city` is not in it.
    CitySubset without(int city) const { return CitySubset{bits & ~(std::uint64_t{1} << city)}; }

    // The subset as an index into a table of 2^cityCount entries: subsets of
    // the same cities get distinct indices, and every proper subset of this
    // one has a smaller index. That last property is what lets a solver fill
    // its table in increasing index order and always find the sub-results.
    std::size_t index() const { return static_cast<std::size_t>(bits); }

    bool operator==(const CitySubset&) const = default;
};
