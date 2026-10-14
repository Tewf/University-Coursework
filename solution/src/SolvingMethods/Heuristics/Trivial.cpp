// The contract and the pseudocode are in include/SolvingMethods/Heuristics/Trivial.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05.

#include "SolvingMethods/Heuristics/Trivial.h"

#include <stdexcept>

Tour solveTrivial(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveTrivial: the graph is not complete");
    }
    Tour tour;
    for (int city = 0; city < graph.vertexCount(); city++) {
        tour.append(city);
    }
    return tour;
}
