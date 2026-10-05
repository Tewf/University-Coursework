// The contract and the pseudocode are in include/SolvingMethods/Heuristics/TwoOpt.h.
// Not implemented yet.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/TwoOpt.h"
#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>

Tour improveWithTwoOpt(Tour tour, const Graph& graph) {
    (void)tour;
    (void)graph;
    throw std::logic_error("improveWithTwoOpt is not implemented yet");
}

Tour solveTwoOpt(const Graph& graph) {
    return improveWithTwoOpt(solveNearestNeighbourFrom(graph, 0), graph);
}
