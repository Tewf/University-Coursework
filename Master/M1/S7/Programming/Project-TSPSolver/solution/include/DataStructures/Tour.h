// The result every solving method returns: an order in which to visit the
// cities, closed by the return to the first one.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from the
// placeholder notes of 2026-10-05.

#pragma once

#include "DataStructures/DistanceMatrix.h"

#include <vector>

// A closed tour over the cities of one DistanceMatrix. `order[i]` is the city
// visited at step i, numbered from 0 like the matrix; the return from the
// last city to `order[0]` is implied, never stored. A struct rather than a
// class: a tour is its order and nothing else, so there is nothing to protect.
struct Tour {
    std::vector<int> order;
};

// True when `tour` visits each of the `cityCount` cities exactly once, which
// is what a .tour file and every solver's contract require.
bool visitsEveryCityOnce(const Tour& tour, int cityCount);

// The length of the closed tour: the sum of the distances between consecutive
// cities, plus the distance from the last city back to the first. A tour of
// one city, or none, has length 0. Does not check the tour is valid.
long long tourLength(const Tour& tour, const DistanceMatrix& distances);
