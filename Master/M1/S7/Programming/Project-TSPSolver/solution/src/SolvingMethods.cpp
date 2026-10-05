// The contract is in include/SolvingMethods.h. This file holds the one table
// that maps a -m name to a method; everything else about a method lives in
// its own pair of files.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods.h"

#include <stdexcept>
#include <utility>

namespace {

// The table: name on the command line, function that implements it. The two
// names the subject requires come first.
const std::pair<const char*, SolvingMethod> solvingMethodTable[] = {
    {"trivial", solveTrivial},
    {"held-karp", solveHeldKarp},
    {"nearest-neighbour", solveNearestNeighbour},
    {"two-opt", solveTwoOpt},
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
