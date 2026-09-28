// The distance matrix every solver works on, read through distanceBetween().
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#pragma once

#include <vector>

// Row i holds i + 1 distances: from city i to cities 0, 1, ..., i, the last
// one being 0. Cities are numbered from 0, one less than in the .tsp file.
// The half above the diagonal is not stored, since the distance is symmetric.
using DistanceMatrix = std::vector<std::vector<int>>;

// The distance between cities `a` and `b`, numbered from 0, in either order.
int distanceBetween(const DistanceMatrix& matrix, int a, int b);
