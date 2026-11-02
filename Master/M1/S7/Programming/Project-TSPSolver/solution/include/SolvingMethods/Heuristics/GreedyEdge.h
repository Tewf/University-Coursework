// The greedy-edge method: the shortest edges first, a baseline for our heuristic
// (issue #3). Described and measured by Bentley, ORSA Journal on Computing 4(4),
// 1992, and by Johnson and McGeoch, 2002; its worst case by Brecklinghaus and
// Hougardy, Operations Research Letters 43(3), 2015 (see the report).
// Header to the algorithm-specification shape (decisions/0004).
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// Problem. A short tour of `graph`, built from its edges in increasing weight.
// Interface.
//   graph: a Graph of n >= 0 cities, weights >= 0.
//   returns: a Tour of the n cities.
// Contract.
//   Precondition: graph is complete; invalid_argument otherwise.
//   Postcondition: the tour visits every city once and starts at city 0 (n >= 1).
//   Its n-1 first edges are those the steps take, ties broken by (u, v); the n-th
//   joins the two ends of that path. No bound on the length in general.
// Technique. Greedy, on edges rather than cities: an edge is kept when the kept
//   edges stay paths, no city of degree 3 and no cycle.
// Steps.
//   if not graph.isComplete(): std::invalid_argument
//   if n <= 3: return the cities in index order    (every tour has the same length)
//   edges = every {u, v}, u < v, sorted by (weight, u, v)
//   degree = n zeros; group[c] = c for every city    (union-find: a group is a path)
//   kept = an empty list of neighbours per city
//   for each edge {u, v} of edges, while fewer than n-1 are kept:
//     if degree[u] < 2 and degree[v] < 2 and root(u) != root(v):
//       keep {u, v}: degree[u]++, degree[v]++, join the groups of u and v
//   a, b = the two cities of degree 1: the ends of the one path left
//   keep {a, b}
//   tour = (0); previous = 0; current = the first kept neighbour of 0
//   while current != 0:
//     tour.append(current)
//     next = the kept neighbour of current that is not previous
//     previous = current; current = next
//   return tour
// Invariants.
//   Edge loop: the kept edges form paths, each the group of its cities; no city
//   has degree above 2. Variant: the edges not yet read.
//   Walk: tour is the cycle from 0 up to previous, each city once. Variant: the
//   cities not in tour.
// Cost. Time O(n^2 log n), the sort of n(n-1)/2 edges; memory O(n^2), the edges.
// Examples.
//   | graph                                  | tour        | length | why                  |
//   | 0 cities                               | empty       | 0      | nothing to visit     |
//   | 3 cities                               | 0 1 2       | the sum| one tour up to direction |
//   | the subject's figure 2                 | 0 1 2 3     | 18     | CD, BC, AB kept, then AD |
//   | five grid cities (tests/ExampleGraphs.h) | 0 2 1 4 3 | 18     | the optimum is 16, nearest neighbour 20 |
// Properties.
//   - visitsEveryCityOnce(n), and order()[0] == 0.
//   - its length is at least the optimum, Held-Karp's.
//   - On an instance with the triangle inequality, at most O(log n) times the
//     optimum, and some instances reach that order (Brecklinghaus and Hougardy, 2015).
// Plan. The examples and properties are tests/test_greedy_edge.cpp.
Tour solveGreedyEdge(const Graph& graph);
