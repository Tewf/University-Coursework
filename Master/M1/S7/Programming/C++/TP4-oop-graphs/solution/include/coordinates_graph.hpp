#pragma once

#include <cstddef>
#include <vector>

#include "complete_graph.hpp"
#include "point.hpp"
#include "weighted_graph.hpp"

// A map: one vertex per point, an edge between every two distinct points
// (CompleteGraph), weighted by the distance between them (WeightedGraph).
//
// Both parents derive from Graph `virtual`ly, so this class holds a single
// Graph: graph.size() or `Graph& g = map;` are not ambiguous, and the edge
// methods are CompleteGraph's final ones.
class CoordinatesGraph : public WeightedGraph, public CompleteGraph {
public:
    // A graph with one vertex per point, vertex i being points[i], whose
    // weights are measured by `distance`: a pointer to any function taking two
    // Points and returning a double, such as euclidean_distance or
    // manhattan_distance (point.hpp). Left out, it is euclidean_distance.
    // Throws std::invalid_argument if distance is nullptr.
    explicit CoordinatesGraph(const std::vector<Point>& points,
                              double (*distance)(const Point&, const Point&) = euclidean_distance);

    // The number of points.
    size_t size() const override;

    // The distance between points i and j, measured by the constructor's `distance`.
    // Throws std::invalid_argument if i or j is not a vertex, or if i == j
    // (there is no edge from a point to itself).
    double get_weight(size_t i, size_t j) const override;

    // The point of vertex i. Throws std::invalid_argument if i is not a vertex.
    Point get_point(size_t i) const;

private:
    std::vector<Point> _points;
    double (*_distance)(const Point&, const Point&);  // the metric given at construction
};
