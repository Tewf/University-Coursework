// The contract and the pseudocode are in
// include/DataStructures/Graph/CoordinatesGraph.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4.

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

std::unique_ptr<Graph> CoordinatesGraph::copy() const {
    return std::make_unique<CoordinatesGraph>(*this);
}

void CoordinatesGraph::setWeight(int, int, int) {
    throw std::logic_error("CoordinatesGraph::addEdge: the weights are distances and cannot be set");
}
