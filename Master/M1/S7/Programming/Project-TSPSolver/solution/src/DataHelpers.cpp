// The contract, formats and sources are in include/DataHelpers.h.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#include "DataHelpers.h"

#include <cmath>
#include <fstream>
#include <stdexcept>

namespace {

// What the specification part of a file says, as far as the reader needs it.
struct InstanceHeader {
    int dimension = 0;
    std::string weightType;    // EDGE_WEIGHT_TYPE: EXPLICIT, EUC_2D, GEO or ATT
    std::string weightFormat;  // EDGE_WEIGHT_FORMAT, given with EXPLICIT
    std::string dataSection;   // the keyword that ends the specification part
};

// `text` without the spaces, tabs and carriage returns at either end.
std::string trim(const std::string& text) {
    const std::string blanks = " \t\r";
    size_t first = text.find_first_not_of(blanks);
    if (first == std::string::npos) {
        return "";
    }
    size_t last = text.find_last_not_of(blanks);
    return text.substr(first, last - first + 1);
}

// Reads the specification part, up to and including the line that opens the
// data part. Keywords the reader does not need (NAME, COMMENT, ...) are skipped.
InstanceHeader readHeader(std::ifstream& file) {
    InstanceHeader header;
    std::string line;
    while (std::getline(file, line)) {
        std::string cleanLine = trim(line);
        if (cleanLine == "NODE_COORD_SECTION" || cleanLine == "EDGE_WEIGHT_SECTION") {
            header.dataSection = cleanLine;
            return header;
        }

        size_t colon = cleanLine.find(':');
        if (colon == std::string::npos) {
            continue;
        }
        std::string keyword = trim(cleanLine.substr(0, colon));
        std::string value = trim(cleanLine.substr(colon + 1));
        if (keyword == "DIMENSION") {
            header.dimension = std::stoi(value);
        } else if (keyword == "EDGE_WEIGHT_TYPE") {
            header.weightType = value;
        } else if (keyword == "EDGE_WEIGHT_FORMAT") {
            header.weightFormat = value;
        }
    }
    throw std::runtime_error("no NODE_COORD_SECTION or EDGE_WEIGHT_SECTION found");
}

// Reads the weights of a LOWER_DIAG_ROW section: row 0 has 1 number, row 1
// has 2, and so on. Line breaks fall anywhere, so the numbers are read one
// at a time with >>, which skips them, and simply placed in reading order.
DistanceMatrix readLowerDiagonalRows(std::ifstream& file, int dimension) {
    DistanceMatrix matrix(dimension);
    for (int row = 0; row < dimension; row++) {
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

}  // namespace

DistanceMatrix readDistanceMatrix(const std::string& instancePath) {
    std::ifstream file(instancePath);
    if (!file) {
        throw std::runtime_error("cannot open " + instancePath);
    }

    InstanceHeader header = readHeader(file);
    if (header.dimension <= 0) {
        throw std::runtime_error("no positive DIMENSION in " + instancePath);
    }

    if (header.dataSection == "EDGE_WEIGHT_SECTION") {
        if (header.weightFormat != "LOWER_DIAG_ROW") {
            throw std::runtime_error("unsupported EDGE_WEIGHT_FORMAT: " + header.weightFormat);
        }
        return readLowerDiagonalRows(file, header.dimension);
    }
    throw std::runtime_error("NODE_COORD_SECTION is not supported yet");
}

int distanceBetween(const DistanceMatrix& matrix, int a, int b) {
    if (a >= b) {
        return matrix[a][b];
    }
    return matrix[b][a];
}
