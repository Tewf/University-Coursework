// The contract and the pseudocode are in include/SolvingMethods/Heuristics/Trivial.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/Trivial.h"

Tour solveTrivial(const Graph& graph) {
    Tour tour;
    for (int city = 0; city < graph.size(); city++) {
        tour.append(city);
    }
    return tour;
}
