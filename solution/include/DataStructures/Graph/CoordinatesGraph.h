// A Graph whose vertices are cities given by coordinates and whose weights
// are computed when asked: the storage for NODE_COORD_SECTION instances.
// One City per vertex, so O(n) space (16 KB at pr1002 against 2 MB for the
// matrix), paid with one distance formula per read. The map of TP4's
// CoordinatesGraph, with TSPLIB's distance functions instead of a metric
// on Points.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from TP4.

#pragma once

#include "DataStructures/Graph.h"
#include "DistanceFunctions.h"

#include <vector>

class CoordinatesGraph : public Graph {
public:
    // A graph with one vertex per city, vertex i being cities[i], whose
    // weights are measured by `distance`: one of the functions of
    // DistanceFunctions.h, as distanceFunctionForWeightType() returns it.
    // Throws std::invalid_argument if distance is nullptr.
    CoordinatesGraph(std::vector<City> cities, DistanceFunction distance);

    int size() const override;

    // The distance between cities i and j by the constructor's function, 0
    // when i == j (the GEO formula would give 1 km from a city to itself).
    //   check both vertices; if i == j: return 0; return distance(cities[i], cities[j])
    int weight(int i, int j) const override;

    // The city of vertex i. Throws std::invalid_argument if i is not a vertex.
    City city(int i) const;

private:
    std::vector<City> cities;
    DistanceFunction distance;
};
