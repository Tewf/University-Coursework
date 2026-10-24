// CompleteGraph whose vertices are cities with coordinates and whose weights are
// computed when asked: the storage for NODE_COORD_SECTION instances, O(n) space.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-24. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph/CompleteGraph.h"
#include "DistanceFunctions.h"

#include <memory>
#include <vector>

class CoordinatesGraph : public CompleteGraph {
public:
    // Vertex i is cities[i]; `distance` is one of DistanceFunctions.h's
    // functions. invalid_argument if distance is nullptr.
    CoordinatesGraph(std::vector<City> cities, DistanceFunction distance);

    int vertexCount() const override;

    //   check both vertices; if u == v: std::invalid_argument
    //   return distance(cities[u], cities[v])
    int weight(int u, int v) const override;

    // keeps the refusing addVertex() visible beside the overload
    using CompleteGraph::addVertex;
    // Refused (logic_error): the weights are distances, so use addCity().
    int addVertex(const std::vector<int>& weightsToOthers) override;

    // Adds a city and returns its vertex number.
    int addCity(City city);

    // The city of vertex u; invalid_argument if u is not a vertex.
    City city(int u) const;

    // The function the weights are computed with, as the constructor got it.
    DistanceFunction distanceFunction() const;

    std::unique_ptr<Graph> copy() const override;

protected:
    // Refused (logic_error), same reason as addVertex.
    void setWeight(int u, int v, int weight) override;

private:
    std::vector<City> cities;
    DistanceFunction distance;
};
