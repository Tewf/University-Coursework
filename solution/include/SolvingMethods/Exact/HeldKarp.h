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

#include "DataStructures/DistanceMatrix.h"
#include "DataStructures/Tour.h"

// The largest instance Held-Karp accepts. The table holds (n-1) 2^(n-1)
// entries of cost and as many of parent; at n = 24 that is about 0.8 GB,
// at n = 26 about 3.5 GB, and this machine has 16 GB. PROVISIONAL: to be
// set from measurement once the solver runs.
inline constexpr int heldKarpMaxCities = 24;

// An optimal tour of `distances`, starting at city 0. Throws
// std::invalid_argument when the instance has more than heldKarpMaxCities
// cities. Among equally short tours, which one is returned is unspecified.
Tour solveHeldKarp(const DistanceMatrix& distances);
