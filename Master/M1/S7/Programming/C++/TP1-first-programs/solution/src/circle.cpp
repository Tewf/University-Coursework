#include "circle.hpp"

#include <numbers>  // std::numbers::pi, which needs C++20 (Q3 and Q4)

double circle_area(double radius) {
    return std::numbers::pi * radius * radius;
}

double circle_circumference(double radius) {
    return 2 * std::numbers::pi * radius;
}
