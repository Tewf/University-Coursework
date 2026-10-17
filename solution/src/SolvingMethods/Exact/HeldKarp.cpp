// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 the size limit with Claude Opus 5.5

#include "SolvingMethods/Exact/HeldKarp.h"

#include "DataStructures/Subset.h"

#include <limits>
#include <stdexcept>

#ifdef _WIN32
#include <windows.h>
#else
#include <unistd.h>
#endif

namespace {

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
    (void)graph;
    throw std::logic_error("solveHeldKarp is not implemented yet");
}
