// The contract and the sources are in include/SolvingMethods/Heuristics/TwoOpt.h.
//
// Not implemented yet. The pseudocode below is the plan, one comment per
// step; each step becomes the code under it and the comment stays.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Heuristics/TwoOpt.h"
#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>

Tour improveWithTwoOpt(Tour tour, const DistanceMatrix& distances) {
    // Notation: n = tour.order.size(); city(i) = tour.order[i mod n], so that
    // the edge (city(n-1), city(0)) closing the tour is handled like any other.
    //
    // 1. improved = true.
    // 2. While improved:
    //      improved = false;
    //      for i in 0 .. n-3, for j in i+2 .. n-1 (and j != n-1 when i == 0,
    //      otherwise the two edges share city(0) and the exchange is void):
    //        a = city(i), b = city(i+1), c = city(j), d = city(j+1);
    //        delta = distance(a,c) + distance(b,d) - distance(a,b) - distance(c,d);
    //        if delta < 0:
    //          reverse tour.order between positions i+1 and j inclusive
    //          (std::reverse), which replaces edges (a,b),(c,d) by (a,c),(b,d);
    //          improved = true.
    // 3. Return tour.
    // Each exchange lowers an integer length by at least 1, so the loop ends.
    // First-improvement rather than best-improvement: simpler, and Johnson
    // and McGeoch report no quality difference worth the extra scan.
    // Cost per pass: O(n^2) distance reads and O(n) per reversal.
    (void)tour;
    (void)distances;
    throw std::logic_error("improveWithTwoOpt is not implemented yet");
}

Tour solveTwoOpt(const DistanceMatrix& distances) {
    return improveWithTwoOpt(solveNearestNeighbourFrom(distances, 0), distances);
}
