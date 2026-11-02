// Implements include/SolvingMethods.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-11-02. DALIA D2, see the report.

#include "SolvingMethods.h"

#include <stdexcept>
#include <utility>

namespace {

// The table: name on the command line, function that implements it. trivial
// and held-karp are the names the subject requires; any other row is ours.
const std::pair<const char*, SolvingMethod> solvingMethodTable[] = {
    {"trivial", solveTrivial},
    {"held-karp", solveHeldKarp},
    {"furthest-pair-insertion", solveFurthestPairInsertion},
    {"random", solveRandom},
    {"nearest-neighbour", solveNearestNeighbour},
    {"greedy-edge", solveGreedyEdge},
};

} // namespace

std::vector<std::string> solvingMethodNames() {
    std::vector<std::string> names;
    for (const auto& [name, method] : solvingMethodTable) {
        names.push_back(name);
    }
    return names;
}

SolvingMethod solvingMethodNamed(const std::string& name) {
    for (const auto& [knownName, method] : solvingMethodTable) {
        if (name == knownName) {
            return method;
        }
    }
    std::string known;
    for (const std::string& knownName : solvingMethodNames()) {
        known += (known.empty() ? "" : ", ") + knownName;
    }
    throw std::invalid_argument("unknown solving method \"" + name + "\"; known: " + known);
}
