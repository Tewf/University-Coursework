// Implements include/SolvingMethods/MethodDescriptions.h.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include "SolvingMethods/MethodDescriptions.h"

#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "SolvingMethods.h"

#include <cmath>
#include <iomanip>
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
     "not settled yet", "not settled yet"},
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
            description.fits = cityCount <= heldKarpMaxCities();
        }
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
             << "\", \"steps\": " << method.steps << ", \"bytes\": " << method.bytes
             << ", \"fits\": " << (method.fits ? "true" : "false")
             << ", \"written\": " << (method.written ? "true" : "false") << "}";
    }
    json << "\n  ]\n}\n";
    return json.str();
}
