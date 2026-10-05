// The contract and the source are in
// include/SolvingMethods/Heuristics/NearestNeighbour.h.
//
// Not implemented yet. The pseudocode below is the plan, one comment per
// step; each step becomes the code under it and the comment stays.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>

Tour solveNearestNeighbourFrom(const DistanceMatrix& distances, int startCity) {
    // 1. Reject a startCity outside [0, cityCount): std::invalid_argument.
    // 2. visited: one bool per city, all false; tour.order: reserve cityCount.
    // 3. current = startCity; mark it visited; append it to the order.
    // 4. Repeat cityCount - 1 times:
    //      scan every city c not yet visited, keep the one with the smallest
    //      distance(current, c), the lowest c on a tie;
    //      mark it visited, append it, current = it.
    // 5. Return the tour (the return to startCity is implied by Tour).
    // Cost: n - 1 scans of n cities, O(n^2) distance reads, O(n) memory.
    (void)distances;
    (void)startCity;
    throw std::logic_error("solveNearestNeighbourFrom is not implemented yet");
}

Tour solveNearestNeighbour(const DistanceMatrix& distances) {
    return solveNearestNeighbourFrom(distances, 0);
}
