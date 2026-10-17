// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1

#include "SolvingMethods.h"

#include <stdexcept>
#include <utility>

namespace {

const std::pair<const char*, SolvingMethod> solvingMethodTable[] = {
    {"trivial", solveTrivial},
    {"held-karp", solveHeldKarp},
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
