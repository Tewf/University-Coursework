// The contract and the format are in include/InstanceReaderWriter/TourWriter.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "InstanceReaderWriter/TourWriter.h"

#include <fstream>
#include <stdexcept>

void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name) {
    std::ofstream file(outputPath);
    if (!file) {
        throw std::runtime_error("cannot write " + outputPath);
    }
    file << "NAME : " << name << "\n";
    file << "TYPE : TOUR\n";
    file << "DIMENSION : " << tour.order().size() << "\n";
    file << "TOUR_SECTION\n";
    for (int city : tour.order()) {
        file << city + 1 << "\n";
    }
    file << "-1\n";
    file << "EOF\n";
}
