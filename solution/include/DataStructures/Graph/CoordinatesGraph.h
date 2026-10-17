// human-written, AI-augmented (DALIA D2) with Claude Fable 5.1.

#pragma once

#include "DataStructures/Graph/CompleteGraph.h"
#include "DistanceFunctions.h"

#include <memory>
#include <vector>

class CoordinatesGraph : public CompleteGraph {
public:
    // initializes a graph where vertex i maps to cities[i] and distances are calculated using the specified metric function
    CoordinatesGraph(std::vector<City> cities, DistanceFunction distance);

    int vertexCount() const override;

    // calculates and returns the geometric distance between cities u and v; throws std::invalid_argument for self-loops (u == v)
    int weight(int u, int v) const override;

    // pulls base class vertex addition blocks into scope to prevent symbol shadowing
    using CompleteGraph::addVertex;

    // refused: edge weights are strictly derived from geometry and cannot be manually assigned; throws std::logic_error
    int addVertex(const std::vector<int>& weightsToOthers) override;

    // appends a new city coordinate to the list and returns its assigned vertex index
    int addCity(City city);

    // returns the raw coordinates of vertex u; throws std::invalid_argument if the index is out of bounds
    City city(int u) const;

    std::unique_ptr<Graph> copy() const override;

protected:
    // refused: geometric edge weights are read-only and cannot be manually set; throws std::logic_error
    void setWeight(int u, int v, int weight) override;

private:
    std::vector<City> cities;
    DistanceFunction distance;
};
