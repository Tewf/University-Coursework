// Integer distances between cities for EUC_2D, GEO and ATT, as TSPLIB 95 defines
// them (TSPLIB 95 specification, section 2). Integers, so the lengths match the published optima.
// AI-assisted with Claude Code (Anthropic) on 2026-09-28. DALIA D2, see the report.

#pragma once

#include <string>

// One city of a NODE_COORD_SECTION. For GEO, x is the latitude and y the
// longitude, written DDD.MM.
struct City {
    double x = 0;
    double y = 0;
};

// EUC_2D, section 2.1: the straight-line distance, rounded to the nearest integer.
int euclideanDistance(City a, City b);

// GEO, section 2.4: kilometres on a sphere the size of the Earth.
int geographicalDistance(City a, City b);

// ATT, section 2.5: the straight-line distance divided by sqrt(10), rounded up.
int pseudoEuclideanDistance(City a, City b);

// Any of the three above: what a CoordinatesGraph measures with.
using DistanceFunction = int (*)(City a, City b);

// The function `weightType` names (EUC_2D, GEO, ATT); runtime_error otherwise.
//   compare weightType with the three names; return the matching function
DistanceFunction distanceFunctionForWeightType(const std::string &weightType);

// The distance `weightType` names between two cities.
//   return distanceFunctionForWeightType(weightType)(a, b)
int distanceForWeightType(City a, City b, const std::string &weightType);
