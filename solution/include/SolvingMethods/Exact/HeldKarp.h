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
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from the placeholder notes of 2026-10-05; the size limit made to
// follow the machine with Claude Opus 5.5 on 2026-10-13.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

#include <cstdint>

// How many cities Held-Karp takes is decided by the memory its two tables
// need, measured against the machine it runs on rather than fixed for one.
//   heldKarpBytesPerState: one state is a cost and a parent, one int each;
//     change it along with the table types in HeldKarp.cpp.
//   heldKarpMemoryFraction: the share of physical memory the tables may take,
//     leaving the rest to the system and to the graph. PROVISIONAL.
//   heldKarpFallbackMaxCities: the limit when the machine cannot report its
//     memory, so it cannot follow the machine and must be safe on any: at 24
//     the tables take 1.5 GB, within half of a 4 GB machine.
inline constexpr std::uint64_t heldKarpBytesPerState = 2 * sizeof(int);
inline constexpr double heldKarpMemoryFraction = 0.5;
inline constexpr int heldKarpFallbackMaxCities = 24;

// The bytes of the two tables for `cityCount` cities: (n-1) 2^(n-1) states of
// heldKarpBytesPerState each. Saturates at the largest std::uint64_t instead
// of overflowing. At n = 24 that is 1.5 GB, at n = 27 14 GB.
std::uint64_t heldKarpTableBytes(int cityCount);

// The largest n whose tables fit in `memoryBytes`, never more than
// subset::Subset can index (MAX_SIZE + 1: city 0 is outside the subsets) and
// never less than 1.
int heldKarpMaxCitiesFor(std::uint64_t memoryBytes);

// The largest instance Held-Karp accepts on this machine:
// heldKarpMaxCitiesFor(heldKarpMemoryFraction x physical memory), or
// heldKarpFallbackMaxCities when the memory cannot be read. Computed once.
// It was the constant 24 until 2026-10-13; on Mohamed's machine (i5-12450H,
// 31 GiB, see reference-machines.md at the project root) it is now 27.
int heldKarpMaxCities();

// An optimal tour of `graph`, starting at city 0. Throws std::invalid_argument
// when the graph has more than heldKarpMaxCities() cities. Among equally short
// tours, which one is returned is unspecified.
//   not complete, or n > heldKarpMaxCities(): std::invalid_argument; n == 1: {0}
//   w = CompleteMatrixGraph(graph): n is a few dozen at most so the matrix is tiny, and the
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
