#include "coordinates_graph.hpp"

#include <stdexcept>

CoordinatesGraph::CoordinatesGraph(const std::vector<Point>& points,
                                   double (*distance)(const Point&, const Point&)) {
    if (distance == nullptr) {
        throw std::invalid_argument("CoordinatesGraph: no distance function given");
    }
    _points = points;
    _distance = distance;
}

size_t CoordinatesGraph::size() const {
    return _points.size();
}

double CoordinatesGraph::get_weight(size_t i, size_t j) const {
    if (!edge_exists(i, j)) {
        throw std::invalid_argument("CoordinatesGraph::get_weight: no edge from a point to itself");
    }
    return _distance(_points[i], _points[j]);
}

Point CoordinatesGraph::get_point(size_t i) const {
    check_vertex(i, "CoordinatesGraph::get_point");
    return _points[i];
}
