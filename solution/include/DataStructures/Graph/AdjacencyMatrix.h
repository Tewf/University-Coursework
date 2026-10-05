// The distance matrix every solver works on, read through distance().
//
// Source: the flat lower-triangle storage is adapted from the `lower_triangle`
// template in the UPDATE section of CodingKnight, "Simple and memory-efficient
// C++ templates for lower-triangle and upper-triangle matrices", Codeforces,
// 2018-07-05, https://codeforces.com/blog/entry/60423 (read on 2026-10-04 through
// its Wayback Machine copy, since Codeforces refuses scripted requests). Changed
// from it: an int matrix rather than a template, cities numbered from 0 rather
// than 1, and distance() reads (a, b) and (b, a) alike, where the original
// get() returns 0 above the diagonal. The blog states no licence.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader; flat storage added on 2026-10-04.

#pragma once

#include <cstddef>
#include <vector>

// The distances between the cities of one instance. Cities are numbered
// from 0, one less than in the .tsp file.
struct DistanceMatrix {
    // The lower triangle, diagonal included, row after row in a single
    // vector: row 0 holds 1 distance, row 1 holds 2, ..., so n(n+1)/2 in all.
    // The half above the diagonal is not stored, since the distance is
    // symmetric. One vector rather than one per row: a single allocation.
    std::vector<int> lowerTriangle;

    // A matrix of `cityCount` cities, every distance 0 until set.
    explicit DistanceMatrix(int cityCount);

    // The number of cities, n.
    int cityCount() const;

    // Stores `distance` between cities `a` and `b`, numbered from 0, in either order.
    void setDistance(int a, int b, int distance);

    // The distance between cities `a` and `b`, numbered from 0, in either order.
    int distance(int a, int b) const;

private:
    int numberOfCities = 0;

    // Where the distance between `row` and `column` sits in lowerTriangle,
    // for row >= column: the rows above it hold 1 + 2 + ... + row distances.
    std::size_t positionOf(int row, int column) const;
};
