// The random method: a tour drawn at random, the score of no method at all, so a
// heuristic's gap is read against it (issue #3). The shuffle is Durstenfeld's,
// Communications of the ACM 7(7), 1964 (see the report).
// Header to the algorithm-specification shape (decisions/0004).
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// The seed solveRandom uses, so that two runs on one instance write the same
// tour. Any value does; the evaluation averages over randomTour's seeds.
inline constexpr unsigned int randomTourSeed = 2026;

// Problem. A tour of `graph` drawn uniformly among the tours that start at city 0.
// Interface.
//   graph: a Graph of n >= 0 cities.  seed: any unsigned int.
//   returns: a Tour of the n cities.
// Contract.
//   Precondition: graph is complete; invalid_argument otherwise.
//   Postcondition: the tour visits every city once and starts at city 0 (n >= 1);
//   the same graph size and seed give the same tour on every machine, since
//   std::mt19937's output is fixed by the standard and the shuffle is written here.
// Technique. Brute force, by chance: Durstenfeld's shuffle of cities 1 .. n-1.
// Steps.
//   if not graph.isComplete(): std::invalid_argument
//   order = 0, 1, ..., n-1
//   generator = std::mt19937(seed)
//   for i from n-1 down to 2:
//     j = 1 + generator() % i          (one of the positions 1 .. i)
//     swap order[i] and order[j]
//   return Tour(order)
// Invariants.
//   Loop: order[i+1 .. n-1] is final; order[1 .. i] holds the cities not yet placed;
//   order[0] stays 0. Variant: i.
// Cost. Time O(n); memory O(n). No weight is read.
// Examples.
//   | graph               | tour                        | why                    |
//   | 0 cities            | empty                       | nothing to shuffle     |
//   | 1 city              | 0                           | the loop does not run  |
//   | 3 cities            | 0 1 2 or 0 2 1              | only city 0 is fixed   |
//   | n cities, seed s, twice | the same tour           | reproducible           |
// Properties.
//   - visitsEveryCityOnce(n), and order()[0] == 0.
//   - its length is at least the optimum, Held-Karp's.
//   - The modulo picks j with a bias below i / 2^32, negligible for the instances here.
// Plan. The examples and properties are tests/test_random_tour.cpp.
Tour randomTour(const Graph& graph, unsigned int seed);

// randomTour(graph, randomTourSeed): the method behind -m random.
Tour solveRandom(const Graph& graph);
