// The contract is in include/SolvingMethods/Heuristics/Trivial.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/Trivial.h"

#include <numeric>

Tour solveTrivial(const DistanceMatrix& distances) {
    Tour tour;
    tour.order.resize(static_cast<std::size_t>(distances.cityCount()));
    std::iota(tour.order.begin(), tour.order.end(), 0);
    return tour;
}
