// AI-assisted with Claude Code (Anthropic) on 2026-10-24 and 2026-11-02: the idea and
// the design are ours, the pseudocode's wording is the AI's; the header was put to the
// algorithm-specification shape (decisions/0004) on 2026-11-02. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// Farthest insertion, published by Rosenkrantz, Stearns and Lewis (1977, see the
// report), started here from the two cities furthest apart.
// Problem. A short tour of `graph`, grown by inserting the city furthest from it.
// Interface.
//   graph: a Graph of n >= 0 cities, weights >= 0.
//   returns: a Tour of the n cities.
// Contract.
//   Precondition: graph is complete; invalid_argument otherwise.
//   Postcondition: the tour visits every city once and starts at city 0; no
//   guarantee on its length.
// Technique. Greedy, by insertion: the order of insertion is the farthest city
//   first, and each insertion takes the cheapest place.
// Steps.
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
// Invariants.
//   Loop: tour is a cycle through exactly the cities inserted, and
//   distanceToTour[c] is the weight from c to its closest city of the tour.
//   Variant: the number of cities outside the tour.
// Cost. Time O(n^2): n insertions, each reading at most n edges and n distances;
//   memory O(n).
// Examples.
//   | graph                     | tour     | length | why                              |
//   | 0 cities                  | empty    | 0      | nothing to visit                 |
//   | 3 cities                  | 0 1 2    | the sum| one tour up to direction         |
//   | the subject's figure 2    | 0 1 2 3  | 18     | AC (8) first, then B, then D     |
//   | five grid cities (tests/ExampleGraphs.h) | 0 1 4 2 3 | 16 | the optimum; greedy edge 18, nearest neighbour 20; ties of added go to the first edge |
// Properties.
//   - visitsEveryCityOnce(n), and order()[0] == 0.
//   - its length is at least the optimum, Held-Karp's.
// Plan. The examples become tests in tests/test_furthest_pair_insertion.cpp; then
//   the row "furthest-pair-insertion" in the table of src/SolvingMethods.cpp.
Tour solveFurthestPairInsertion(const Graph& graph);
