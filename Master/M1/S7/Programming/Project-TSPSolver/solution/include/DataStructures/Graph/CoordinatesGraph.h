// A CompleteGraph whose vertices are cities given by coordinates and whose
// weights are computed when asked: the storage for NODE_COORD_SECTION
// instances. One City per vertex, so O(n) space (16 KB at pr1002 against
// 2 MB for the matrix), paid with one distance formula per read. The map
// of TP4's CoordinatesGraph, with TSPLIB's distance functions instead of a
// metric on Points. A weight cannot be set: it is the distance, so addEdge
// is refused and a vertex is added by its coordinates.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from TP4.

#pragma once

#include "DataStructures/Graph/CompleteGraph.h"
#include "DistanceFunctions.h"

#include <memory>
#include <vector>

class CoordinatesGraph : public CompleteGraph {
public:
    // A graph with one vertex per city, vertex i being cities[i], whose
    // weights are measured by `distance`: one of the functions of
    // DistanceFunctions.h, as distanceFunctionForWeightType() returns it.
    // Throws std::invalid_argument if distance is nullptr.
    CoordinatesGraph(std::vector<City> cities, DistanceFunction distance);

    int vertexCount() const override;

    // The distance between cities u and v by the constructor's function.
    //   check both vertices; if u == v: std::invalid_argument
    //   return distance(cities[u], cities[v])
    int weight(int u, int v) const override;

    // Keeps CompleteGraph::addVertex() visible beside the overload below,
    // so the refusal is reachable and not hidden by name.
    using CompleteGraph::addVertex;
    // Refused, std::logic_error: the weights are the distances between the
    // cities, so a vertex is added with addCity().
    int addVertex(const std::vector<int>& weightsToOthers) override;

    // Adds a city and returns its vertex number.
    int addCity(City city);

    // The city of vertex u. Throws std::invalid_argument if u is not a vertex.
    City city(int u) const;

    std::unique_ptr<Graph> copy() const override;

protected:
    // Refused, std::logic_error, for the same reason as addVertex.
    void setWeight(int u, int v, int weight) override;

private:
    std::vector<City> cities;
    DistanceFunction distance;
};
