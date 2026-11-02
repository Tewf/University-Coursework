// Implements include/SolvingMethods/Heuristics/GreedyEdge.h.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include "SolvingMethods/Heuristics/GreedyEdge.h"

#include <algorithm>
#include <stdexcept>
#include <vector>

namespace {

struct Edge {
    int weight;
    int u;
    int v;
};

// Sorts by weight, then by u, then by v, so that ties always fall the same way.
bool lighterEdge(const Edge& first, const Edge& second) {
    if (first.weight != second.weight) {
        return first.weight < second.weight;
    }
    if (first.u != second.u) {
        return first.u < second.u;
    }
    return first.v < second.v;
}

// The city that stands for the group of `city` (union-find): two cities are in
// the same path exactly when they have the same root. On the way up, each city
// is pointed at its grandparent, so the chains stay short.
int rootOf(std::vector<int>& group, int city) {
    while (group[city] != city) {
        group[city] = group[group[city]];
        city = group[city];
    }
    return city;
}

} // namespace

Tour solveGreedyEdge(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveGreedyEdge: the graph is not complete");
    }
    const int cityCount = graph.vertexCount();
    Tour tour;
    if (cityCount <= 3) {
        for (int city = 0; city < cityCount; city++) {
            tour.append(city);
        }
        return tour;
    }

    std::vector<Edge> edges;
    for (int u = 0; u < cityCount; u++) {
        for (int v = u + 1; v < cityCount; v++) {
            edges.push_back(Edge{graph.weight(u, v), u, v});
        }
    }
    std::sort(edges.begin(), edges.end(), lighterEdge);

    std::vector<int> degree(cityCount, 0);
    std::vector<int> group(cityCount);
    for (int city = 0; city < cityCount; city++) {
        group[city] = city;
    }
    std::vector<std::vector<int>> kept(cityCount);
    int keptCount = 0;
    for (const Edge& edge : edges) {
        if (keptCount == cityCount - 1) {
            break;
        }
        if (degree[edge.u] < 2 && degree[edge.v] < 2 &&
            rootOf(group, edge.u) != rootOf(group, edge.v)) {
            group[rootOf(group, edge.u)] = rootOf(group, edge.v);
            degree[edge.u]++;
            degree[edge.v]++;
            kept[edge.u].push_back(edge.v);
            kept[edge.v].push_back(edge.u);
            keptCount++;
        }
    }

    // One path through every city is left: close it between its two ends.
    std::vector<int> ends;
    for (int city = 0; city < cityCount; city++) {
        if (degree[city] == 1) {
            ends.push_back(city);
        }
    }
    kept[ends[0]].push_back(ends[1]);
    kept[ends[1]].push_back(ends[0]);

    tour.append(0);
    int previous = 0;
    int current = kept[0][0];
    while (current != 0) {
        tour.append(current);
        int next = kept[current][0];
        if (next == previous) {
            next = kept[current][1];
        }
        previous = current;
        current = next;
    }
    return tour;
}
