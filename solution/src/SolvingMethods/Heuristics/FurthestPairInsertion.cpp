// Implements include/SolvingMethods/Heuristics/FurthestPairInsertion.h.
// AI-assisted with Claude Code (Anthropic) on 2026-11-02: the body translated into C++ from our header's steps. DALIA D2, see the report.

#include "SolvingMethods/Heuristics/FurthestPairInsertion.h"

#include <algorithm>
#include <stdexcept>
#include <vector>

Tour solveFurthestPairInsertion(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveFurthestPairInsertion: the graph is not complete");
    }
    const int n = graph.vertexCount();
    if (n <= 3) {
        Tour tour;
        for (int city = 0; city < n; city++) {
            tour.append(city);
        }
        return tour;
    }

    // The two cities furthest apart; the first pair (u, v), u < v, on a tie.
    int a = 0;
    int b = 1;
    for (int u = 0; u < n; u++) {
        for (int v = u + 1; v < n; v++) {
            if (graph.weight(u, v) > graph.weight(a, b)) {
                a = u;
                b = v;
            }
        }
    }
    std::vector<int> tour = {a, b};

    // distanceToTour[c]: the weight from c to its closest city of the tour;
    // -1 for a city already in the tour.
    std::vector<int> distanceToTour(n, -1);
    for (int c = 0; c < n; c++) {
        if (c != a && c != b) {
            distanceToTour[c] = std::min(graph.weight(a, c), graph.weight(b, c));
        }
    }

    for (int inserted = 2; inserted < n; inserted++) {
        // The city outside furthest from the tour; the smallest index on a tie.
        int far = -1;
        for (int c = 0; c < n; c++) {
            if (distanceToTour[c] != -1 && (far == -1 || distanceToTour[c] > distanceToTour[far])) {
                far = c;
            }
        }

        // The edge (u, v) of the tour where far adds least; the closing edge
        // (last, first) is the one with i == size - 1. The first edge on a tie.
        const int size = static_cast<int>(tour.size());
        int bestPlace = 0;
        long long bestAdded = 0;
        for (int i = 0; i < size; i++) {
            const int u = tour[i];
            const int v = tour[(i + 1) % size];
            const long long added = static_cast<long long>(graph.weight(u, far)) + graph.weight(far, v) - graph.weight(u, v);
            if (i == 0 || added < bestAdded) {
                bestAdded = added;
                bestPlace = i;
            }
        }
        tour.insert(tour.begin() + bestPlace + 1, far);

        distanceToTour[far] = -1;
        for (int c = 0; c < n; c++) {
            if (distanceToTour[c] != -1) {
                distanceToTour[c] = std::min(distanceToTour[c], graph.weight(far, c));
            }
        }
    }

    // Rotate so that city 0 comes first.
    int start = 0;
    while (tour[start] != 0) {
        start++;
    }
    Tour result;
    for (int i = 0; i < n; i++) {
        result.append(tour[(start + i) % n]);
    }
    return result;
}
