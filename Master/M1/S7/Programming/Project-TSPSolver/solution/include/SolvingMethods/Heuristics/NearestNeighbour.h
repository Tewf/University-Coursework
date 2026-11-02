// The nearest-neighbour method: the classic cheap construction, a baseline for
// our heuristic (issue #3). Analysed by Rosenkrantz, Stearns and Lewis, SIAM
// Journal on Computing 6(3), 1977 (see the report).
// Header to the algorithm-specification shape (decisions/0004).
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// Problem. A short tour of `graph`, built by always going to the closest city left.
// Interface.
//   graph: a Graph of n >= 0 cities, weights >= 0.
//   returns: a Tour of the n cities.
// Contract.
//   Precondition: graph is complete; invalid_argument otherwise.
//   Postcondition: the tour visits every city once and starts at city 0 (n >= 1);
//   each next city is a closest unvisited one to the previous, the smallest index
//   on a tie. No bound on the length in general.
// Technique. Greedy: each step takes the best choice in sight and never revises it.
// Steps.
//   if not graph.isComplete(): std::invalid_argument
//   if n == 0: return the empty tour
//   visited = n flags at false; visited[0] = true
//   tour = (0); current = 0
//   repeat n-1 times:
//     next = the unvisited city c with the smallest graph.weight(current, c),
//            the smallest c on a tie
//     tour.append(next); visited[next] = true; current = next
//   return tour
// Invariants.
//   Loop: tour is a path from 0 through exactly the visited cities, and current
//   is its last city. Variant: the number of unvisited cities.
// Cost. Time O(n^2): n-1 steps of at most n weight reads; memory O(n).
// Examples.
//   | graph                                  | tour        | length | why                  |
//   | 0 cities                               | empty       | 0      | nothing to visit     |
//   | 1 city                                 | 0           | 0      | the loop does not run|
//   | the subject's figure 2                 | 0 1 2 3     | 18     | the optimum here     |
//   | five grid cities (tests/ExampleGraphs.h) | 0 1 2 3 4 | 20     | the optimum is 16; 1 and 2 tie at 3 from 0 |
// Properties.
//   - visitsEveryCityOnce(n), and order()[0] == 0.
//   - its length is at least the optimum, Held-Karp's.
//   - On an instance with the triangle inequality, at most (ceil(log2 n) + 1) / 2
//     times the optimum (Rosenkrantz, Stearns and Lewis, 1977).
// Plan. The examples and properties are tests/test_nearest_neighbour.cpp.
Tour solveNearestNeighbour(const Graph& graph);
