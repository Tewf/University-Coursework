// The contract and the pseudocode are in
// include/SolvingMethods/Heuristics/NearestNeighbour.h. Not implemented yet.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>

Tour solveNearestNeighbourFrom(const Graph& graph, int startCity) {
    (void)graph;
    (void)startCity;
    throw std::logic_error("solveNearestNeighbourFrom is not implemented yet");
}

Tour solveNearestNeighbour(const Graph& graph) {
    return solveNearestNeighbourFrom(graph, 0);
}
