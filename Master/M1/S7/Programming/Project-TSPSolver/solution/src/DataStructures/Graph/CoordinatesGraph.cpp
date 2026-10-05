// The contract and the pseudocode are in
// include/DataStructures/Graph/CoordinatesGraph.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#include "DataStructures/Graph/CoordinatesGraph.h"

#include <stdexcept>

CoordinatesGraph::CoordinatesGraph(std::vector<City> cities, DistanceFunction distance)
    : cities(std::move(cities)), distance(distance) {
    if (distance == nullptr) {
        throw std::invalid_argument("CoordinatesGraph: no distance function");
    }
}

int CoordinatesGraph::size() const {
    return static_cast<int>(cities.size());
}

int CoordinatesGraph::weight(int i, int j) const {
    checkVertex(i, "CoordinatesGraph::weight");
    checkVertex(j, "CoordinatesGraph::weight");
    if (i == j) {
        return 0;
    }
    return distance(cities[static_cast<std::size_t>(i)], cities[static_cast<std::size_t>(j)]);
}

City CoordinatesGraph::city(int i) const {
    checkVertex(i, "CoordinatesGraph::city");
    return cities[static_cast<std::size_t>(i)];
}
