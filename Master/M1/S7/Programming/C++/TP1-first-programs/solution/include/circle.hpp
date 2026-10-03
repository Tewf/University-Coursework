#pragma once

// Area of a circle of the given radius, pi * radius^2, with pi taken from
// std::numbers::pi. A negative radius is not rejected: the formula is applied as is.
double circle_area(double radius);

// Circumference of a circle of the given radius, 2 * pi * radius.
// A negative radius gives a negative result rather than an error.
double circle_circumference(double radius);
