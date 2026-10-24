// Implements include/InstanceReaderWriter/TourWriter.h.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05, 2026-10-13 and 2026-10-24. DALIA D2, see the report.

#include "InstanceReaderWriter/TourWriter.h"

#include <filesystem>
#include <fstream>
#include <stdexcept>

void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name) {
    // Create the folders on the way, so "out/burma14.tour" works in a fresh
    // clone. The error_code version does not throw: if a folder cannot be
    // made, opening the file below fails and reports it.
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

std::string tourPath(const std::string& outputPath, const std::string& instancePath,
                     const std::string& methodName) {
    // A path ending with a separator is a folder even before it exists.
    bool isFolder = !outputPath.empty() && outputPath.back() == '/';
    if (!isFolder) {
        std::error_code ignored;
        isFolder = std::filesystem::is_directory(outputPath, ignored);
    }
    if (!isFolder) {
        return outputPath;
    }
    const std::string fileName = std::filesystem::path(instancePath).stem().string() + "-" + methodName + ".tour";
    return (std::filesystem::path(outputPath) / fileName).string();
}
