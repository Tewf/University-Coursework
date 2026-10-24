// AI-assisted with Claude Code (Anthropic) on 2026-10-24: the idea and the design are
// ours, the pseudocode's wording is the AI's. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// Farthest insertion, published by Rosenkrantz, Stearns and Lewis (1977, see the
// report), started here from the two cities furthest apart.
// A tour of `graph` visiting every city once, starting at city 0: no guarantee on its
// length. Time O(n^2), memory O(n).
// invalid_argument if the graph is not complete.
//   if not graph.isComplete(): std::invalid_argument
//   n <= 3: the cities in order
//   a, b = the two cities with the largest weight between them
//   tour = (a, b)
//   distanceToTour[c] = min(w(a, c), w(b, c)), for every other city c
//   while a city is outside the tour:
//     far = the city outside with the largest distanceToTour
//     for each edge (u, v) of the tour, the closing one (last, first) included:
//       added = w(u, far) + w(far, v) - w(u, v)
//     insert far between the u and v of the smallest added
//     for every city c outside: distanceToTour[c] = min(distanceToTour[c], w(far, c))
//   rotate the tour so that city 0 comes first; return it
Tour solveFurthestPairInsertion(const Graph& graph);
