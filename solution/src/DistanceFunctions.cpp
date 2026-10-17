// Human-written, AI-augmented (DALIA D2) with Claude Opus 5.5 

#include "DistanceFunctions.h"

#include <cmath>
#include <stdexcept>

int euclideanDistance(City a, City b) {
    double xDifference = a.x - b.x;
    double yDifference = a.y - b.y;
    double distance = std::sqrt(xDifference * xDifference + yDifference * yDifference);
    return static_cast<int>(std::round(distance));
}

double geographicalToRadians(double degreesAndMinutes) {
    const double pi = 3.141592; 
    int degrees = static_cast<int>(degreesAndMinutes);
    double minutes = degreesAndMinutes - degrees;
    return pi * (degrees + 5.0 * minutes / 3.0) / 180.0;
}

int geographicalDistance(City a, City b) {
    const double earthRadius = 6378.388; 
    double latitudeA = geographicalToRadians(a.x);
    double longitudeA = geographicalToRadians(a.y);
    double latitudeB = geographicalToRadians(b.x);
    double longitudeB = geographicalToRadians(b.y);

    double q1 = std::cos(longitudeA - longitudeB);
    double q2 = std::cos(latitudeA - latitudeB);
    double q3 = std::cos(latitudeA + latitudeB);
    double angle = std::acos(0.5 * ((1.0 + q1) * q2 - (1.0 - q1) * q3));
    return static_cast<int>(earthRadius * angle + 1.0);
}

int pseudoEuclideanDistance(City a, City b) {
    double xDifference = a.x - b.x;
    double yDifference = a.y - b.y;
    double distance = std::sqrt((xDifference * xDifference + yDifference * yDifference) / 10.0);
    int rounded = static_cast<int>(std::round(distance));
    if (rounded < distance) {
        return rounded + 1;
    }
    return rounded;
}

DistanceFunction distanceFunctionForWeightType(const std::string& weightType) {
    if (weightType == "EUC_2D") {
        return euclideanDistance;
    }
    if (weightType == "GEO") {
        return geographicalDistance;
    }
    if (weightType == "ATT") {
        return pseudoEuclideanDistance;
    }
    throw std::runtime_error("unsupported EDGE_WEIGHT_TYPE: " + weightType);
}

int distanceForWeightType(City a, City b, const std::string& weightType) {
    return distanceFunctionForWeightType(weightType)(a, b);
}
