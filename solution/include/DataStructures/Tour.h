// structural wrapper for storing and validating a travelling salesman permutation path.
// human-written, ai-augmented (dalia d2) with claude fable 5.1.

#pragma once

#include "DataStructures/Graph.h"
#include <ostream>
#include <vector>

class Tour {
public:
    // initializes an empty tour sequence container
    Tour() = default;

    // initializes a tour with a predefined sequence of city nodes
    explicit Tour(std::vector<int> order);

    // returns a read-only reference to the node sequence vector; return trip to node 0 is implied
    const std::vector<int>& order() const;

    // appends a city node to the end of the current tour path
    void append(int city);

    // validates that the tour visits every city in the graph layout exactly once
    bool visitsEveryCityOnce(int cityCount) const;

    // computes the total round-trip distance of the closed tour layout using edge costs from the graph
    long long length(const Graph& graph) const;

    // streams the sequence of nodes separated by spaces, shifted to standard 1-based indexing
    friend std::ostream& operator<<(std::ostream& out, const Tour& tour);

private:
    std::vector<int> cities;
};
