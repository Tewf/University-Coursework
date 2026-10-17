// Held-Karp dynamic programming (subject, 2.4.2): the exact method. Time O(n^2 2^n),
// memory O(n 2^n). Held and Karp, J. SIAM 10(1), 1962.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-13. DALIA D2, see the report.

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
// once; 27 on the reference machine (reference-machines.md).
int heldKarpMaxCities();

// An optimal tour starting at city 0; invalid_argument above heldKarpMaxCities().
// Which of several optimal tours is returned is unspecified.
//   not complete, or n > heldKarpMaxCities(): std::invalid_argument; n == 1: {0}
//   w = CompleteMatrixGraph(graph): the inner loop reads it n^2 2^n times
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
// Time: sum over S of |S| (|S| - 1), i.e. O(n^2 2^n); memory as above.
Tour solveHeldKarp(const Graph& graph);
