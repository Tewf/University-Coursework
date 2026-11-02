// Implements include/SolvingMethods/Heuristics/RandomTour.h.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include "SolvingMethods/Heuristics/RandomTour.h"

#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

Tour randomTour(const Graph& graph, unsigned int seed) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("randomTour: the graph is not complete");
    }
    const int cityCount = graph.vertexCount();
    std::vector<int> order;
    for (int city = 0; city < cityCount; city++) {
        order.push_back(city);
    }
    // mt19937: the standard library's Mersenne Twister; its numbers are the same
    // on every compiler. std::shuffle is not used because its algorithm is not.
    std::mt19937 generator(seed);
    for (int i = cityCount - 1; i >= 2; i--) {
        const int j = 1 + static_cast<int>(generator() % static_cast<unsigned int>(i));
        std::swap(order[i], order[j]);
    }
    return Tour(order);
}

Tour solveRandom(const Graph& graph) {
    return randomTour(graph, randomTourSeed);
}
