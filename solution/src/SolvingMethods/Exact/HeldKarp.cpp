// Implements include/SolvingMethods/Exact/HeldKarp.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05, 2026-10-13 and 2026-11-02: the body translated into C++ from our header's steps. DALIA D2, see the report.

#include "SolvingMethods/Exact/HeldKarp.h"

#include "DataStructures/Subset.h"

#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#else
#include <unistd.h>
#endif

namespace {

// The machine's physical memory in bytes, or 0 when it cannot be read.
// POSIX sysconf (_SC_PHYS_PAGES is not in POSIX itself but Linux, macOS and
// the BSDs provide it: man 3 sysconf) and, on Windows, GlobalMemoryStatusEx.
// Total rather than currently free memory, so the limit is the same on every
// run of one machine.
std::uint64_t physicalMemoryBytes() {
#ifdef _WIN32
    MEMORYSTATUSEX status{};
    status.dwLength = sizeof(status);
    if (!GlobalMemoryStatusEx(&status)) {
        return 0;
    }
    return status.ullTotalPhys;
#else
    const long pages = sysconf(_SC_PHYS_PAGES);
    const long pageSize = sysconf(_SC_PAGE_SIZE);
    if (pages <= 0 || pageSize <= 0) {
        return 0;
    }
    return static_cast<std::uint64_t>(pages) * static_cast<std::uint64_t>(pageSize);
#endif
}

}  // namespace

std::uint64_t heldKarpTableBytes(int cityCount) {
    constexpr std::uint64_t saturated = std::numeric_limits<std::uint64_t>::max();
    if (cityCount <= 1) {
        return 0;
    }
    const std::uint64_t otherCities = static_cast<std::uint64_t>(cityCount - 1);
    if (otherCities >= std::numeric_limits<std::uint64_t>::digits) {
        return saturated;
    }
    const std::uint64_t subsets = std::uint64_t{1} << otherCities;
    const std::uint64_t bytesPerSubset = otherCities * heldKarpBytesPerState;
    if (subsets > saturated / bytesPerSubset) {
        return saturated;
    }
    return subsets * bytesPerSubset;
}

int heldKarpMaxCitiesFor(std::uint64_t memoryBytes) {
    const int subsetLimit = static_cast<int>(subset::Subset::MAX_SIZE) + 1;
    int cities = 1;
    while (cities < subsetLimit && heldKarpTableBytes(cities + 1) <= memoryBytes) {
        ++cities;
    }
    return cities;
}

int heldKarpMaxCities() {
    // static: kept between calls, so the memory is read at the first call
    // only. 0 means "not computed yet", since every real limit is at least 1.
    static int limit = 0;
    if (limit == 0) {
        const std::uint64_t memory = physicalMemoryBytes();
        if (memory == 0) {
            limit = heldKarpFallbackMaxCities;
        } else {
            const double budget = static_cast<double>(memory) * heldKarpMemoryFraction;
            limit = heldKarpMaxCitiesFor(static_cast<std::uint64_t>(budget));
        }
    }
    return limit;
}

Tour solveHeldKarp(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveHeldKarp: the graph is not complete");
    }
    const int n = graph.vertexCount();
    if (n > heldKarpMaxCities()) {
        throw std::invalid_argument("solveHeldKarp: " + std::to_string(n) +
                                    " cities, more than the " +
                                    std::to_string(heldKarpMaxCities()) +
                                    " this machine's memory allows");
    }
    if (n <= 1) {
        Tour tour;
        if (n == 1) {
            tour.append(0);
        }
        return tour;
    }

    // The weights in a plain n x n array: the inner loop reads them n^2 2^n
    // times, and a Graph's weight() is a virtual call that checks its vertices.
    std::vector<int> weights(static_cast<size_t>(n) * n, 0);
    for (int u = 0; u < n; u++) {
        for (int v = 0; v < n; v++) {
            if (u != v) {
                weights[static_cast<size_t>(u) * n + v] = graph.weight(u, v);
            }
        }
    }

    // City c of 1 .. n-1 is bit c-1 of a subset's bits, so S is the integer
    // S.bits() of a subset::Subset of the n-1 other cities. The two tables have
    // one row per subset and one column per city k of 1 .. n-1 (column k-1).
    const int others = n - 1;
    const unsigned long long subsetCount = 1ULL << others;
    const unsigned long long full = subsetCount - 1;
    const int unreached = std::numeric_limits<int>::max();
    std::vector<int> cost(subsetCount * others, unreached);
    std::vector<int> parent(subsetCount * others, -1);

    for (int k = 1; k < n; k++) {
        const unsigned long long only = 1ULL << (k - 1);
        cost[only * others + (k - 1)] = weights[k];
        parent[only * others + (k - 1)] = 0;
    }

    // By increasing bits: S minus k is smaller than S, so its row is final.
    for (unsigned long long bits = 1; bits <= full; bits++) {
        for (int k = 1; k < n; k++) {
            const unsigned long long kBit = 1ULL << (k - 1);
            if ((bits & kBit) == 0) {
                continue;
            }
            const unsigned long long rest = bits & ~kBit;
            if (rest == 0) {
                continue;  // the base case, filled above
            }
            int best = unreached;
            int bestParent = -1;
            for (int j = 1; j < n; j++) {
                if ((rest & (1ULL << (j - 1))) == 0) {
                    continue;
                }
                const int candidate = cost[rest * others + (j - 1)] + weights[static_cast<size_t>(j) * n + k];
                if (candidate < best) {
                    best = candidate;
                    bestParent = j;
                }
            }
            cost[bits * others + (k - 1)] = best;
            parent[bits * others + (k - 1)] = bestParent;
        }
    }

    // Close the tour: the best last city before the return to 0.
    long long bestLength = std::numeric_limits<long long>::max();
    int last = -1;
    for (int k = 1; k < n; k++) {
        const long long length = static_cast<long long>(cost[full * others + (k - 1)]) + weights[static_cast<size_t>(k) * n];
        if (length < bestLength) {
            bestLength = length;
            last = k;
        }
    }

    // Walk the parents back from (full, last), then reverse.
    std::vector<int> backwards;
    unsigned long long bits = full;
    int k = last;
    while (bits != 0) {
        backwards.push_back(k);
        const int next = parent[bits * others + (k - 1)];
        bits = bits & ~(1ULL << (k - 1));
        k = next;
    }
    backwards.push_back(0);
    std::vector<int> order(backwards.rbegin(), backwards.rend());
    return Tour(order);
}
