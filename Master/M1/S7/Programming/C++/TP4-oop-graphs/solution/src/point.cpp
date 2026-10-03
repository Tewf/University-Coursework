#include "point.hpp"

#include <cmath>

double euclidean_distance(const Point& a, const Point& b) {
    double dx = a.x - b.x;
    double dy = a.y - b.y;
    return std::sqrt(dx * dx + dy * dy);
}

double manhattan_distance(const Point& a, const Point& b) {
    return std::fabs(a.x - b.x) + std::fabs(a.y - b.y);
}
