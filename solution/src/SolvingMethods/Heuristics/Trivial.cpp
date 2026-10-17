// Implements include/SolvingMethods/Heuristics/Trivial.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#include "SolvingMethods/Heuristics/Trivial.h"

#include <stdexcept>

Tour solveTrivial(const Graph& graph) {
    if (!graph.isComplete()) {
        throw std::invalid_argument("solveTrivial: the graph is not complete");
    }
    Tour tour;
    for (int city = 0; city < graph.vertexCount(); city++) {
        tour.append(city);
    }
    return tour;
}
