// The contract and the source are in include/DataStructures/DistanceMatrix.h.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader; flat storage added on 2026-10-04.

#include "DataStructures/DistanceMatrix.h"

DistanceMatrix::DistanceMatrix(int cityCount) {
    numberOfCities = cityCount;
    std::size_t n = static_cast<std::size_t>(cityCount);
    lowerTriangle.resize(n * (n + 1) / 2);
}

int DistanceMatrix::cityCount() const {
    return numberOfCities;
}

std::size_t DistanceMatrix::positionOf(int row, int column) const {
    std::size_t i = static_cast<std::size_t>(row);
    std::size_t j = static_cast<std::size_t>(column);
    return i * (i + 1) / 2 + j;
}

void DistanceMatrix::setDistance(int a, int b, int distance) {
    if (a >= b) {
        lowerTriangle.at(positionOf(a, b)) = distance;
    } else {
        lowerTriangle.at(positionOf(b, a)) = distance;
    }
}

int DistanceMatrix::distance(int a, int b) const {
    if (a >= b) {
        return lowerTriangle[positionOf(a, b)];
    }
    return lowerTriangle[positionOf(b, a)];
}
