// The contract, formats and sources are in include/DataHelpers.h.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#include "DataHelpers.h"

#include <algorithm>
#include <cmath>
#include <fstream>
#include <sstream>
#include <stdexcept>

// One city of a NODE_COORD_SECTION.
struct City {
    double x = 0;
    double y = 0;
};

// Reads the weights of a LOWER_DIAG_ROW section: row 0 has 1 number, row 1
// has 2, and so on. Line breaks fall anywhere, so the numbers are read one
// at a time with >>, which skips them, and simply placed in reading order.
DistanceMatrix readLowerDiagonalRows(std::ifstream& file, int cityCount) {
    DistanceMatrix matrix(cityCount);
    for (int row = 0; row < cityCount; row++) {
        for (int column = 0; column <= row; column++) {
            int weight = 0;
            if (!(file >> weight)) {
                throw std::runtime_error("EDGE_WEIGHT_SECTION has fewer weights than DIMENSION needs");
            }
            matrix[row].push_back(weight);
        }
    }
    return matrix;
}

// Reads the `cityCount` lines of a NODE_COORD_SECTION. The index at the
// start of each line is skipped: in the provided files it is always 1, 2, ...
std::vector<City> readCities(std::ifstream& file, int cityCount) {
    std::vector<City> cities;
    for (int i = 0; i < cityCount; i++) {
        int index = 0;
        City city;
        if (!(file >> index >> city.x >> city.y)) {
            throw std::runtime_error("NODE_COORD_SECTION has fewer cities than DIMENSION says");
        }
        cities.push_back(city);
    }
    return cities;
}

// EUC_2D, spec section 2.1: the straight-line distance, rounded to the
// nearest integer.
int euclideanDistance(City a, City b) {
    double xDifference = a.x - b.x;
    double yDifference = a.y - b.y;
    return static_cast<int>(std::round(std::sqrt(xDifference * xDifference + yDifference * yDifference)));
}

// A GEO coordinate, written DDD.MM (degrees, then minutes), in radians.
// The spec takes the degrees with nint(), but that would read 39.57 as
// 40 degrees minus 43 minutes; the integer part is what the published
// optima were computed with (see the commit adding GEO for the check).
double geographicalToRadians(double degreesAndMinutes) {
    const double pi = 3.141592;  // the spec's value, not M_PI
    int degrees = static_cast<int>(degreesAndMinutes);
    double minutes = degreesAndMinutes - degrees;
    return pi * (degrees + 5.0 * minutes / 3.0) / 180.0;
}

// GEO, spec section 2.4: the distance in kilometres between two points on
// a sphere the size of the Earth, x being the latitude and y the longitude.
int geographicalDistance(City a, City b) {
    const double earthRadius = 6378.388;  // kilometres, the spec's value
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

// ATT, spec section 2.5: a "pseudo-Euclidean" distance, the straight-line
// distance divided by sqrt(10) and rounded up.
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

// The distance between two different cities, as `weightType` defines it.
int distanceBetweenCities(City a, City b, const std::string& weightType) {
    if (weightType == "EUC_2D") {
        return euclideanDistance(a, b);
    }
    if (weightType == "GEO") {
        return geographicalDistance(a, b);
    }
    if (weightType == "ATT") {
        return pseudoEuclideanDistance(a, b);
    }
    throw std::runtime_error("unsupported EDGE_WEIGHT_TYPE: " + weightType);
}

// Fills the lower triangle from coordinates. The diagonal is set to 0 by
// hand: the GEO formula only holds for two different cities, and would
// give 1 kilometre from a city to itself.
DistanceMatrix computeDistances(const std::vector<City>& cities, const std::string& weightType) {
    int cityCount = static_cast<int>(cities.size());
    DistanceMatrix matrix(cityCount);
    for (int row = 0; row < cityCount; row++) {
        for (int column = 0; column < row; column++) {
            matrix[row].push_back(distanceBetweenCities(cities[row], cities[column], weightType));
        }
        matrix[row].push_back(0);
    }
    return matrix;
}

DistanceMatrix readDistanceMatrix(const std::string& instancePath) {
    std::ifstream file(instancePath);
    if (!file) {
        throw std::runtime_error("cannot open " + instancePath);
    }

    // The specification part: one `KEYWORD : VALUE` line each, until the line
    // naming the data section. Keywords not needed here (NAME, COMMENT, ...)
    // are skipped.
    int cityCount = 0;  // the DIMENSION keyword
    std::string weightType;
    std::string weightFormat;
    std::string dataSection;
    std::string line;
    while (dataSection.empty() && std::getline(file, line)) {
        // "DIMENSION: 17" and "DIMENSION : 17" both occur; with the colon
        // turned into a space, >> reads them the same way.
        std::replace(line.begin(), line.end(), ':', ' ');
        std::stringstream words(line);
        std::string keyword;
        words >> keyword;
        if (keyword == "DIMENSION") {
            words >> cityCount;
        } else if (keyword == "EDGE_WEIGHT_TYPE") {
            words >> weightType;
        } else if (keyword == "EDGE_WEIGHT_FORMAT") {
            words >> weightFormat;
        } else if (keyword == "NODE_COORD_SECTION" || keyword == "EDGE_WEIGHT_SECTION") {
            dataSection = keyword;
        }
    }

    if (cityCount <= 0) {
        throw std::runtime_error("no positive DIMENSION in " + instancePath);
    }
    if (dataSection == "EDGE_WEIGHT_SECTION") {
        if (weightFormat != "LOWER_DIAG_ROW") {
            throw std::runtime_error("unsupported EDGE_WEIGHT_FORMAT: " + weightFormat);
        }
        return readLowerDiagonalRows(file, cityCount);
    }
    if (dataSection == "NODE_COORD_SECTION") {
        std::vector<City> cities = readCities(file, cityCount);
        return computeDistances(cities, weightType);
    }
    throw std::runtime_error("no NODE_COORD_SECTION or EDGE_WEIGHT_SECTION in " + instancePath);
}

int distanceBetween(const DistanceMatrix& matrix, int a, int b) {
    if (a >= b) {
        return matrix[a][b];
    }
    return matrix[b][a];
}
