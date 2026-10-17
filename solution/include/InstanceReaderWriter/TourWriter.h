// exporter interface to write computed tsp paths into standardized tsplib solution files.
// human-written, ai-augmented (dalia d2) with claude fable 5.1.

#pragma once

#include "DataStructures/Tour.h"
#include <string>

// exports the tour path to a standardized solution file, automatically creating any missing output directories; throws std::runtime_error on i/o failure
void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name);
