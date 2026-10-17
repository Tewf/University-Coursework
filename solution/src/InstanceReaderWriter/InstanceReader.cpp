//Human-written, AI-augmented (DALIA D2) with Claude Opus 5.5 

#include "InstanceReaderWriter/InstanceReader.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"

#include "DistanceFunctions.h"

#include <algorithm>
#include <fstream>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <vector>

std::unique_ptr<CompleteMatrixGraph> readLowerDiagonalRows(std::ifstream& file, int cityCount) {
    auto graph = std::make_unique<CompleteMatrixGraph>(cityCount);
    for (int row = 0; row < cityCount; row++) {
        for (int column = 0; column <= row; column++) {
            int weight = 0;
            if (!(file >> weight)) {
                throw std::runtime_error(
                    "EDGE_WEIGHT_SECTION has fewer weights than DIMENSION needs");
            }
            if (row != column) {
                graph->addEdge(row, column, weight);
            }
        }
    }
    return graph;
}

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

std::unique_ptr<Graph> readGraph(const std::string& instancePath) {
    std::ifstream file(instancePath);
    if (!file) {
        throw std::runtime_error("cannot open " + instancePath);
    }

    int cityCount = 0;
    std::string weightType;
    std::string weightFormat;
    std::string dataSection;
    std::string line;
    while (dataSection.empty() && std::getline(file, line)) {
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
        return std::make_unique<CoordinatesGraph>(readCities(file, cityCount),
                                                  distanceFunctionForWeightType(weightType));
    }
    throw std::runtime_error("no NODE_COORD_SECTION or EDGE_WEIGHT_SECTION in " + instancePath);
}
