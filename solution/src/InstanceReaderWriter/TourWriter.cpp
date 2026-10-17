//Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 

#include "InstanceReaderWriter/TourWriter.h"

#include <filesystem>
#include <fstream>
#include <stdexcept>

void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name) {
    const std::filesystem::path folder = std::filesystem::path(outputPath).parent_path();
    if (!folder.empty()) {
        std::error_code ignored;
        std::filesystem::create_directories(folder, ignored);
    }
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
