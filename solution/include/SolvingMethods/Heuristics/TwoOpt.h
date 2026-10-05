// The 2-opt improvement heuristic (subject, section 2.4.3): repeatedly take
// two edges of the tour that cross, replace them by the two that do not, and
// stop when no such pair is left. Each exchange is a reversal of one segment
// of the tour.
//
// Source: Croes, "A method for solving traveling-salesman problems",
// Operations Research 6(6), 1958. The neighbourhood and its O(n^2) scan per
// pass are as in Johnson and McGeoch, "The traveling salesman problem: a case
// study in local optimization", in Aarts and Lenstra (eds.), Local Search in
// Combinatorial Optimization, 1997, section 3.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// `tour` after 2-opt: a tour no longer than `tour`, over the same cities, in
// which no two edges can be exchanged for a shorter pair. `tour` must visit
// every city of `graph` once. Terminates: every exchange shortens an integer
// length by at least 1.
//   order = tour.order() as a vector; n = its size; city(i) = order[i mod n]
//   improved = true
//   while improved:
//     improved = false
//     for i in 0 .. n-3, for j in i+2 .. n-1, skipping j == n-1 when i == 0
//     (those two edges share city 0; the exchange would be void):
//       a = city(i), b = city(i+1), c = city(j), d = city(j+1)
//       delta = w(a,c) + w(b,d) - w(a,b) - w(c,d)
//       if delta < 0: std::reverse(order, from i+1 to j inclusive);
//                     improved = true      // edges (a,b),(c,d) -> (a,c),(b,d)
//   return Tour(order)
// First improvement rather than best improvement: simpler, and Johnson and
// McGeoch report no quality difference worth the extra scan.
Tour improveWithTwoOpt(Tour tour, const Graph& graph);

// 2-opt applied to the nearest-neighbour tour from city 0: the SolvingMethod
// signature, and the method meant to run where Held-Karp cannot.
//   return improveWithTwoOpt(solveNearestNeighbourFrom(graph, 0), graph)
Tour solveTwoOpt(const Graph& graph);
