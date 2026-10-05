// The contract and the sources are in include/SolvingMethods/Exact/HeldKarp.h.
//
// Not implemented yet. The pseudocode below is the plan, one comment per
// step; each step becomes the code under it and the comment stays.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "SolvingMethods/Exact/HeldKarp.h"
#include "DataStructures/CitySubset.h"

#include <stdexcept>

Tour solveHeldKarp(const DistanceMatrix& distances) {
    // Notation: n = cityCount; the start is city 0; S ranges over subsets of
    // the other cities {1, ..., n-1}, held as a CitySubset; k ranges over S.
    // c(S, k) = shortest path from 0 through all of S, ending at k.
    //
    // 1. n > heldKarpMaxCities: throw std::invalid_argument naming the limit.
    //    n == 1: return the tour {0}.
    // 2. Tables, indexed [S.index()][k]: cost (int, "unreached" sentinel) and
    //    parent (int, the city before k on the best path). 2^n rows is twice
    //    what is needed since bit 0 is never set; halve it by indexing S
    //    without city 0 if memory is the limit, and measure first.
    // 3. Base: for k in 1..n-1: cost[{k}][k] = distance(0, k); parent = 0.
    // 4. For S from index 2 up to allCities(n).without(0).index(), skipping
    //    any S that contains 0: every proper subset of S has a smaller index
    //    (CitySubset::index), so increasing order visits sub-results first.
    //      for k in S, with R = S.without(k) non-empty:
    //        cost[S][k] = min over j in R of cost[R][j] + distance(j, k);
    //        parent[S][k] = the j that gave the minimum.
    // 5. Close the tour: F = allCities(n).without(0);
    //    best = min over k in F of cost[F][k] + distance(k, 0); keep that k.
    // 6. Backtrack: S = F, k = best k; while S non-empty:
    //      push k; next = parent[S][k]; S = S.without(k); k = next.
    //    Push 0, reverse, return as the Tour.
    // Time: step 4 is sum over S of |S| (|S|-1) = O(n^2 2^n) distance reads.
    // Memory: two tables of (n-1) 2^(n-1) ints, the figure in the header.
    (void)distances;
    throw std::logic_error("solveHeldKarp is not implemented yet");
}
