// math utilities for calculating compliant integer distances between city coordinates.
// human-written, ai-augmented (dalia d2) with claude opus 5.5

#pragma once

#include <string>

// structural representation of a single city coordinate point
struct City {
    double x = 0;
    double y = 0;
};

// computes standard straight-line 2d euclidean distance rounded to the nearest integer
int euclideanDistance(City a, City b);

// computes great-circle distance in kilometers on a spherical earth projection from geographical coordinates
int geographicalDistance(City a, City b);

// computes pseudo-euclidean distance rounded up for att-type weight metrics
int pseudoEuclideanDistance(City a, City b);

// generic function pointer mapping signature for two-city distance calculation strategies
using DistanceFunction = int (*)(City a, City b);

// resolves the weight type descriptor string into a concrete distance function pointer; throws std::runtime_error if type is unsupported
DistanceFunction distanceFunctionForWeightType(const std::string &weightType);

// evaluates the distance metric for a specified weight type directly between two cities
int distanceForWeightType(City a, City b, const std::string &weightType);
