// Implements include/SolvingMethods/MethodDescriptions.h.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include "SolvingMethods/MethodDescriptions.h"

#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "SolvingMethods.h"

#include <chrono>
#include <cmath>
#include <iomanip>
#include <limits>
#include <sstream>
#include <stdexcept>

namespace {

// The idea and the costs of each method, as its header states them.
struct KnownMethod {
    const char* name;
    const char* idea;
    const char* time;
    const char* memory;
};

const KnownMethod knownMethods[] = {
    {"trivial", "the cities in index order: a valid tour, nothing optimised", "O(n)", "O(n)"},
    {"held-karp", "exact: dynamic programming over the subsets of cities (Held and Karp, 1962)",
     "O(n^2 2^n)", "O(n 2^n)"},
};

// Whether `method` is written: run on three cities, it does not throw "not
// written yet". invalid_argument is a logic_error too, so it is caught first:
// a method that refuses an instance is written.
bool isWritten(SolvingMethod method) {
    CompleteMatrixGraph threeCities(3);
    threeCities.addEdge(0, 1, 1);
    threeCities.addEdge(0, 2, 1);
    threeCities.addEdge(1, 2, 1);
    try {
        method(threeCities);
    } catch (const std::invalid_argument&) {
        return true;
    } catch (const std::logic_error&) {
        return false;
    } catch (const std::exception&) {
        return true;
    }
    return true;
}

} // namespace

double secondsPerStep() {
    // static: kept between calls, so the step is timed at the first call only.
    // 0 means "not timed yet".
    static double measured = 0;
    if (measured == 0) {
        std::vector<int> table(stepTimingTableInts, 1);
        std::vector<int> weights(1024, 1);
        unsigned long long place = 1;
        int best = std::numeric_limits<int>::max();
        // steady_clock: a clock that only moves forward, the one made for timing.
        const std::chrono::steady_clock::time_point start = std::chrono::steady_clock::now();
        for (int step = 0; step < stepTimingSteps; ++step) {
            // The next place jumps across the table, as the subsets S \ {k} do.
            place = (place * 1664525 + 1013904223) % stepTimingTableInts;
            const int candidate = table[place] + weights[step % 1024];
            if (candidate < best) {
                best = candidate;
            }
        }
        const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
        // volatile: the compiler must really write `best`, so it keeps the loop
        // that computes it instead of removing it as useless.
        volatile int kept = best;
        (void)kept;
        measured = elapsed.count() / stepTimingSteps;
    }
    return measured;
}

std::vector<MethodDescription> describeMethods(int cityCount) {
    std::vector<MethodDescription> descriptions;
    for (const std::string& name : solvingMethodNames()) {
        MethodDescription description;
        description.name = name;
        description.idea = "no description yet";
        description.time = "no description yet";
        description.memory = "no description yet";
        for (const KnownMethod& known : knownMethods) {
            if (name == known.name) {
                description.idea = known.idea;
                description.time = known.time;
                description.memory = known.memory;
            }
        }
        const double n = cityCount;
        if (name == "trivial") {
            description.steps = n;
            description.bytes = n * sizeof(int);
        }
        if (name == "held-karp") {
            // The sum over the subsets S of {1 .. n-1} of |S| (|S| - 1).
            if (cityCount >= 3) {
                description.steps = (n - 1) * (n - 2) * std::pow(2.0, n - 3);
            }
            description.bytes = static_cast<double>(heldKarpTableBytes(cityCount));
            description.fitsUpTo = heldKarpMaxCities();
            description.fits = cityCount <= heldKarpMaxCities();
        }
        description.seconds = description.steps * secondsPerStep();
        description.written = isWritten(solvingMethodNamed(name));
        descriptions.push_back(description);
    }
    return descriptions;
}

std::string methodDescriptionsJson(int cityCount) {
    std::ostringstream json;
    json << std::setprecision(6);
    json << "{\n  \"cityCount\": " << cityCount << ",\n  \"methods\": [";
    bool first = true;
    for (const MethodDescription& method : describeMethods(cityCount)) {
        if (!first) {
            json << ",";
        }
        first = false;
        json << "\n    {\"name\": \"" << method.name << "\", \"idea\": \"" << method.idea
             << "\", \"time\": \"" << method.time << "\", \"memory\": \"" << method.memory
             << "\", \"steps\": " << method.steps << ", \"seconds\": " << method.seconds
             << ", \"bytes\": " << method.bytes << ", \"fitsUpTo\": " << method.fitsUpTo
             << ", \"fits\": " << (method.fits ? "true" : "false")
             << ", \"written\": " << (method.written ? "true" : "false") << "}";
    }
    json << "\n  ]\n}\n";
    return json.str();
}
