// The Held-Karp dynamic programme (subject, section 2.4.2): the exact method
// the subject requires. With city 0 fixed as the start, c(S, k) is the length
// of the shortest path from 0 through every city of S ending at k in S; the
// table is filled by increasing subsets and the optimal tour read back from
// it. Time O(n^2 2^n), memory O(n 2^n).
//
// Source: Held and Karp, "A dynamic programming approach to sequencing
// problems", J. SIAM 10(1), 1962; the same recurrence appears independently
// in Bellman, "Dynamic programming treatment of the travelling salesman
// problem", J. ACM 9(1), 1962.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from the
// placeholder notes of 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// The largest instance Held-Karp accepts. The tables hold (n-1) 2^(n-1)
// entries of cost and as many of parent; at n = 24 that is about 0.8 GB,
// at n = 26 about 3.5 GB, and this machine has 16 GB. PROVISIONAL: to be
// set from measurement once the solver runs.
inline constexpr int heldKarpMaxCities = 24;

// An optimal tour of `graph`, starting at city 0. Throws std::invalid_argument
// when the graph has more than heldKarpMaxCities cities. Among equally short
// tours, which one is returned is unspecified.
//   not complete, or n > heldKarpMaxCities: std::invalid_argument; n == 1: {0}
//   w = CompleteMatrixGraph(graph): n <= 24 so the matrix is tiny, and the
//       inner loop reads it n^2 2^n times, so no formula or list scan is paid twice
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
