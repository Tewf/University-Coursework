// Implements include/SolvingMethods/Heuristics/NearestNeighbour.h.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include "SolvingMethods/Heuristics/NearestNeighbour.h"

#include <stdexcept>
#include <vector>

Tour solveNearestNeighbour(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveNearestNeighbour: the graph is not complete");
    }
    const int cityCount = graph.vertexCount();
    Tour tour;
    if (cityCount == 0) {
        return tour;
    }
    std::vector<bool> visited(cityCount, false);
    int current = 0;
    visited[current] = true;
    tour.append(current);
    for (int step = 1; step < cityCount; step++) {
        // -1: no candidate yet. The strict < keeps the smallest index on a tie,
        // since the cities are read in increasing order.
        int next = -1;
        for (int city = 0; city < cityCount; city++) {
            if (visited[city]) {
                continue;
            }
            if (next == -1 || graph.weight(current, city) < graph.weight(current, next)) {
                next = city;
            }
        }
        tour.append(next);
        visited[next] = true;
        current = next;
    }
    return tour;
}
