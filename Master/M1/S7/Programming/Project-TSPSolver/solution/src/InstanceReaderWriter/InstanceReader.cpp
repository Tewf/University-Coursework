// The contract and the formats are in include/InstanceReaderWriter/InstanceReader.h.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#include "InstanceReaderWriter/InstanceReader.h"

#include "DistanceFunctions.h"

#include <algorithm>
#include <fstream>
#include <sstream>
#include <stdexcept>
#include <vector>

// Reads the weights of a LOWER_DIAG_ROW section: row 0 has 1 number, row 1
// has 2, and so on. Line breaks fall anywhere, so the numbers are read one
// at a time with >>, which skips them, and simply placed in reading order.
DistanceMatrix readLowerDiagonalRows(std::ifstream& file, int cityCount) {
    DistanceMatrix matrix(cityCount);
    for (int row = 0; row < cityCount; row++) {
        for (int column = 0; column <= row; column++) {
            int weight = 0;
            if (!(file >> weight)) {
                throw std::runtime_error(
                    "EDGE_WEIGHT_SECTION has fewer weights than DIMENSION needs");
            }
            matrix.setDistance(row, column, weight);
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

// Fills the lower triangle from coordinates. The diagonal is set to 0 by
// hand: the GEO formula only holds for two different cities, and would
// give 1 kilometre from a city to itself.
DistanceMatrix computeDistances(const std::vector<City>& cities, const std::string& weightType) {
    int cityCount = static_cast<int>(cities.size());
    DistanceMatrix matrix(cityCount);
    for (int row = 0; row < cityCount; row++) {
        for (int column = 0; column < row; column++) {
            matrix.setDistance(row, column, distanceForWeightType(cities[row], cities[column], weightType));
        }
        matrix.setDistance(row, row, 0);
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
    int cityCount = 0; // the DIMENSION keyword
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
