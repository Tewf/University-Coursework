// Held-Karp dynamic programming (subject, 2.4.2): the exact method. Time O(n^2 2^n),
// memory O(n 2^n). Held and Karp, J. SIAM 10(1), 1962.
// Header to the algorithm-specification shape (decisions/0004) on 2026-11-02.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05, 2026-10-13 and 2026-11-02. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

#include <cstdint>

// The size limit follows the memory of the machine, not a fixed n.
//   bytes per state: a cost and a parent, one int each (the tables in HeldKarp.cpp)
//   memory fraction: the share of physical memory the tables may take. PROVISIONAL.
//   fallback: when the memory cannot be read; 24 is 1.5 GB, safe on a 4 GB machine
inline constexpr std::uint64_t heldKarpBytesPerState = 2 * sizeof(int);
inline constexpr double heldKarpMemoryFraction = 0.5;
inline constexpr int heldKarpFallbackMaxCities = 24;

// The bytes of the two tables: (n-1) 2^(n-1) states of heldKarpBytesPerState
// each; saturates instead of overflowing. n = 24: 1.5 GB, n = 27: 14 GB.
std::uint64_t heldKarpTableBytes(int cityCount);

// The largest n whose tables fit in `memoryBytes`; at most Subset::MAX_SIZE + 1
// (city 0 is outside the subsets), at least 1.
int heldKarpMaxCitiesFor(std::uint64_t memoryBytes);

// The largest instance accepted on this machine: heldKarpMaxCitiesFor(fraction
// x physical memory), or the fallback when the memory cannot be read. Computed
// once; 27 on a laptop with 31 GiB.
int heldKarpMaxCities();

// Problem. A shortest tour of `graph`.
// Interface.
//   graph: a Graph of n >= 0 cities, weights >= 0.
//   returns: a Tour of the n cities.
// Contract.
//   Precondition: graph is complete and n <= heldKarpMaxCities(); invalid_argument otherwise.
//   Postcondition: the tour visits every city once, starts at city 0, and no tour
//   of `graph` is shorter. Which of several optimal tours is returned is unspecified.
// Technique. Dynamic programming: the shortest path from 0 through a subset S
//   ending at k is built from those through S minus k (Held and Karp, 1962).
// Steps.
//   not complete, or n > heldKarpMaxCities(): std::invalid_argument; n == 1: {0}
//   w = the weights, copied once into an n x n array: the inner loop reads them n^2 2^n times
//   S: a subset::Subset of {1 .. n-1}, indexed by S.bits(); k: a city of S
//   cost[S][k] = "unreached", parent[S][k] = -1, for all S, k
//   base: for k in 1 .. n-1: cost[{k}][k] = w(0, k); parent = 0
//   for S by increasing bits (every proper subset comes before S), 0 not in S:
//     for k in S, with R = S minus k not empty:
//       cost[S][k] = min over j in R of cost[R][j] + w(j, k)
//       parent[S][k] = the j of that minimum
//   F = {1 .. n-1}; best k = argmin over k of cost[F][k] + w(k, 0)
//   backtrack: S = F, k = best k; while S not empty:
//     push k; next = parent[S][k]; S = S minus k; k = next
//   push 0; reverse; return as a Tour
// Invariants.
//   Subset loop: when S is reached, cost[R][j] is final for every proper subset R
//   of S, since R.bits() < S.bits(). Variant: the subsets not yet read.
//   cost[S][k]: the length of a shortest path from 0 through exactly S, ending at k.
//   Backtrack: S holds the cities not yet pushed. Variant: |S|.
// Cost. Time: sum over S of |S| (|S| - 1), i.e. O(n^2 2^n); memory as above.
// Examples.
//   | graph                     | tour            | length | why                     |
//   | 0 cities                  | empty           | 0      | nothing to visit        |
//   | 1 city                    | 0               | 0      | no subset to fill       |
//   | the subject's figure 2    | 0 1 2 3 or 0 3 2 1 | 18  | the subject's own value |
//   | five grid cities (tests/ExampleGraphs.h) | length 16 | 16 | below greedy edge's 18 |
//   | burma14, ulysses16        | lengths 3323, 6859 | the published optima | issue #1 |
// Properties.
//   - visitsEveryCityOnce(n), and order()[0] == 0.
//   - its length is at most every other method's on the same instance.
// Plan. The examples become tests in tests/test_held_karp.cpp, beside the limit's.
Tour solveHeldKarp(const Graph& graph);
