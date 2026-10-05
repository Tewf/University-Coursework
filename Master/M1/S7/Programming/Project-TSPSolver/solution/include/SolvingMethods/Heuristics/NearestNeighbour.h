// The nearest-neighbour construction heuristic: from the current city, go to
// the closest city not yet visited, until none is left. O(n^2) time and O(n)
// memory, so it runs on every provided instance in well under a second; it
// is the starting tour of TwoOpt.h and the fallback when Held-Karp's memory
// runs out.
//
// Source: Rosenkrantz, Stearns and Lewis, "An analysis of several heuristics
// for the traveling salesman problem", SIAM J. Comput. 6(3), 1977, which also
// proves the length is at most (1/2)(ceil(log2 n) + 1) times the optimum on
// metric instances.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// The nearest-neighbour tour of `graph` from `startCity`, which must be a
// vertex (std::invalid_argument otherwise). Ties go to the lowest-numbered
// city, so the result is deterministic.
//   check startCity is a vertex
//   visited = n flags at false; tour = empty
//   current = startCity; visited[current] = true; tour.append(current)
//   repeat n - 1 times:
//     next = the unvisited city c with the smallest graph.weight(current, c),
//            the lowest c on a tie
//     visited[next] = true; tour.append(next); current = next
//   return tour
Tour solveNearestNeighbourFrom(const Graph& graph, int startCity);

// solveNearestNeighbourFrom(graph, 0): the SolvingMethod signature.
Tour solveNearestNeighbour(const Graph& graph);
