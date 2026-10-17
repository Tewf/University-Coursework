// Writes a Tour in the TOUR format the subject specifies (section 2.3).
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-13. DALIA D2, see the report.

#pragma once

#include "DataStructures/Tour.h"

#include <string>

// Writes `tour` to `outputPath`, creating the folders on the way and
// overwriting the file. Does not check the tour.
//   NAME : <name> / TYPE : TOUR / DIMENSION : <cities> / TOUR_SECTION
//   one city per line, numbered from 1 as in the .tsp file; then -1, then EOF
//   runtime_error if the file cannot be opened
void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name);
