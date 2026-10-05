// The nearest-neighbour construction heuristic: from the current city, go to
// the closest city not yet visited, until none is left. Linear memory and
// O(n^2) time, so it runs on every provided instance in well under a second,
// which makes it the starting tour for improvement heuristics (TwoOpt.h) and
// the fallback when Held-Karp's memory runs out.
//
// Source: Rosenkrantz, Stearns and Lewis, "An analysis of several heuristics
// for the traveling salesman problem", SIAM J. Comput. 6(3), 1977, which also
// proves the length is at most (1/2)(ceil(log2 n) + 1) times the optimum on
// metric instances.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/DistanceMatrix.h"
#include "DataStructures/Tour.h"

// The nearest-neighbour tour of `distances` starting from `startCity`, which
// must be a city of the instance (0 <= startCity < cityCount; throws
// std::invalid_argument otherwise). Ties go to the lowest-numbered city, so
// the result is deterministic.
Tour solveNearestNeighbourFrom(const DistanceMatrix& distances, int startCity);

// solveNearestNeighbourFrom with startCity 0: the SolvingMethod signature.
Tour solveNearestNeighbour(const DistanceMatrix& distances);
