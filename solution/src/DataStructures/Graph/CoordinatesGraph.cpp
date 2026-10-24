// Implements include/DataStructures/Graph/CoordinatesGraph.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-24. DALIA D2, see the report.

#include "DataStructures/Graph/CoordinatesGraph.h"

#include <stdexcept>

CoordinatesGraph::CoordinatesGraph(std::vector<City> cities, DistanceFunction distance)
    : cities(std::move(cities)), distance(distance) {
    if (distance == nullptr) {
        throw std::invalid_argument("CoordinatesGraph: no distance function");
    }
}

int CoordinatesGraph::vertexCount() const {
    return static_cast<int>(cities.size());
}

int CoordinatesGraph::weight(int u, int v) const {
    checkVertex(u, "CoordinatesGraph::weight");
    checkVertex(v, "CoordinatesGraph::weight");
    if (u == v) {
        throw std::invalid_argument("CoordinatesGraph::weight: no edge from a city to itself");
    }
    return distance(cities[static_cast<std::size_t>(u)], cities[static_cast<std::size_t>(v)]);
}

int CoordinatesGraph::addVertex(const std::vector<int>&) {
    throw std::logic_error("CoordinatesGraph::addVertex: the weights are distances; use addCity");
}

int CoordinatesGraph::addCity(City city) {
    cities.push_back(city);
    return vertexCount() - 1;
}

City CoordinatesGraph::city(int u) const {
    checkVertex(u, "CoordinatesGraph::city");
    return cities[static_cast<std::size_t>(u)];
}

DistanceFunction CoordinatesGraph::distanceFunction() const {
    return distance;
}

std::unique_ptr<Graph> CoordinatesGraph::copy() const {
    return std::make_unique<CoordinatesGraph>(*this);
}

void CoordinatesGraph::setWeight(int, int, int) {
    throw std::logic_error("CoordinatesGraph::addEdge: the weights are distances and cannot be set");
}
