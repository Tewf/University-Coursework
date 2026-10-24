// Our heuristic, from Mohamed's idea: start from the two cities furthest apart, the
// extremes of the instance, draw the outline of the tour first and fill it in after,
// so that it never goes back and forth. It is farthest insertion (Rosenkrantz, Stearns
// and Lewis, SIAM J. Comput. 6(3), 1977) started from the furthest pair. The first
// form of the idea, a path grown from both extremes by nearest city then closed by
// their edge, the longest of the graph, was measured worse than nearest neighbour
// (branch third-method, plans/third-method/furthest-pair/).
// Generated with Claude Code (Anthropic) on 2026-10-24 from Mohamed's idea. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// A tour of `graph` visiting every city once, starting at city 0. No guarantee on
// its length: a median of 7.8 % above the optimum on the provided instances, and a
// good start for 2-opt. O(n^2) time, O(n) memory; weights only, so it runs on the
// instances without coordinates too.
//   if not graph.isComplete(): std::invalid_argument
//   n <= 3: the cities in order (every tour has the same length)
//   a, b = the two cities with the largest weight between them      the extremes
//   tour = (a, b): the loop a -> b -> a
//   distanceToTour[c] = min(w(a, c), w(b, c)), for every other city c
//   while a city is outside the tour:                                n - 2 times
//     far = the city outside with the largest distanceToTour         the next extreme
//     for each edge (u, v) of the tour, the closing one (last, first) included:
//       added = w(u, far) + w(far, v) - w(u, v)
//     insert far between the u and v of the smallest added           the outline grows
//     for every city c outside: distanceToTour[c] = min(distanceToTour[c], w(far, c))
//   rotate the tour so that city 0 comes first; return it
// Each insertion splits one edge of the outline in two, and the cities left are
// handled the same way: the idea's recursion, written as a loop.
Tour solveFurthestPairInsertion(const Graph& graph);
