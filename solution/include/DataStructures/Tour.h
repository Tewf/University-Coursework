// The result every solving method returns: the order in which the cities are
// visited, closed by the return to the first one.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from the placeholder notes of 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"

#include <ostream>
#include <vector>

class Tour {
public:
    // An empty tour, to be filled with append().
    Tour() = default;

    // A tour visiting `order` in that order; cities numbered from 0 like Graph.
    explicit Tour(std::vector<int> order);

    // The cities in visiting order. The return to order()[0] is implied.
    const std::vector<int>& order() const;

    // Adds `city` after the last one.
    void append(int city);

    // True when the tour visits each of the `cityCount` cities exactly once.
    //   if order.size() != cityCount: return false
    //   seen = cityCount flags at false
    //   for each city in order: if city out of range or seen[city]: return false
    //                           seen[city] = true
    //   return true
    bool visitsEveryCityOnce(int cityCount) const;

    // The length of the closed tour on `graph`; 0 for fewer than two cities.
    // Throws std::invalid_argument if two consecutive cities are not joined.
    //   length = 0
    //   for i in 0 .. n-2: length += graph.weight(order[i], order[i+1])
    //   length += graph.weight(order[n-1], order[0])
    //   return length
    long long length(const Graph& graph) const;

    // Prints the cities separated by spaces, numbered from 1 as in the files.
    friend std::ostream& operator<<(std::ostream& out, const Tour& tour);

private:
    std::vector<int> cities;
};
