// Our heuristic, Mohamed's idea: start from the two cities furthest apart, the
// extremes of the instance, draw the outline of the tour first and fill it in after,
// so that it never goes back and forth. Measured before it was planned (branch
// third-method, plans/third-method/furthest-pair/), the idea works as an outline, not
// as a path: a path grown from both extremes by nearest city, then closed by their
// edge, the longest of the graph, is worse than nearest neighbour on 13 of the 15
// instances with a published optimum. The form kept is farthest insertion (Rosenkrantz,
// Stearns and Lewis, SIAM J. Comput. 6(3), 1977) started from the furthest pair.
// AI-assisted with Claude Code (Anthropic) on 2026-10-24: the idea and the design are
// ours, the pseudocode's wording is the AI's. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// A tour of `graph` visiting every city once, starting at city 0. No guarantee on its
// length: 7.6 % above the optimum as a median on the 15 instances with a published
// optimum, 12.8 % at worst, shorter than nearest neighbour's on all 15; and a good
// start for 2-opt. Weights only, so it runs on the instances without coordinates too.
// Time O(n^2), memory O(n). invalid_argument if the graph is not complete.
//   if not graph.isComplete(): std::invalid_argument
//   n <= 3: the cities in order (every tour has the same length)
//   a, b = the two cities with the largest weight between them      n(n-1)/2 readings
//   tour = (a, b): the loop a -> b -> a
//   distanceToTour[c] = min(w(a, c), w(b, c)), for every other city c
//   while a city is outside the tour:                                n - 2 times
//     far = the city outside with the largest distanceToTour         n readings
//     for each edge (u, v) of the tour, the closing one (last, first) included:
//       added = w(u, far) + w(far, v) - w(u, v)                       one per edge
//     insert far between the u and v of the smallest added
//     for every city c outside: distanceToTour[c] = min(distanceToTour[c], w(far, c))
//   rotate the tour so that city 0 comes first; return it
// The cost: about 2 n^2 readings. The edge scan alone is n^2 / 2 whatever the order,
// so no order of insertion brings the method under n^2. Why `far` is recomputed rather
// than taken from one sort in n log n: which city is farthest from the tour changes as
// the tour grows, and an order fixed by a sort before the tour exists was measured at
// the same median but 24.6 % at worst (pr1002), against 12.8 %.
// Each insertion splits one edge of the outline in two, and the cities left are handled
// the same way: the idea's recursion, written as a loop.
Tour solveFurthestPairInsertion(const Graph& graph);
