// The distance between two cities given by coordinates, for each
// EDGE_WEIGHT_TYPE of the provided instances, as TSPLIB 95 defines it
// (handout/tsplib95.pdf, section 2).
//
// Every distance is an integer: the published optimal tour lengths are sums
// of these integers, so that is what makes our results comparable to them.
//
// Human-written, AI-augmented (DALIA D2) with Claude Opus 5.5 (Anthropic) on
// 2026-09-28, from our first draft of the reader.

#pragma once

#include <string>

// One city of a NODE_COORD_SECTION. For GEO, x is the latitude and y the
// longitude, both written DDD.MM: degrees, then minutes.
struct City {
    double x = 0;
    double y = 0;
};

// EUC_2D, section 2.1: the straight-line distance, rounded to the nearest integer.
int euclideanDistance(City a, City b);

// GEO, section 2.4: the distance in kilometres between two different points
// on a sphere the size of the Earth.
int geographicalDistance(City a, City b);

// ATT, section 2.5: the straight-line distance divided by sqrt(10), rounded up.
int pseudoEuclideanDistance(City a, City b);

// Any of the three functions above: what a CoordinatesGraph measures with.
using DistanceFunction = int (*)(City a, City b);

// The function `weightType` names: "EUC_2D", "GEO" or "ATT". Throws
// std::runtime_error for any other weight type.
//   compare weightType with the three names; return the matching function
DistanceFunction distanceFunctionForWeightType(const std::string &weightType);

// The distance `weightType` names between two different cities.
//   return distanceFunctionForWeightType(weightType)(a, b)
int distanceForWeightType(City a, City b, const std::string &weightType);
