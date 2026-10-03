#pragma once

// A point of the plane, for instance a place on a map in kilometres.
struct Point {
    double x;
    double y;
};

// The straight-line distance between a and b: sqrt((ax - bx)^2 + (ay - by)^2).
double euclidean_distance(const Point& a, const Point& b);

// The distance along the axes, as on a grid of streets: |ax - bx| + |ay - by|.
double manhattan_distance(const Point& a, const Point& b);
