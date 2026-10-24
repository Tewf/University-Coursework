// Writes a Tour in the TOUR format the subject specifies (section 2.3).
// AI-assisted with Claude Code (Anthropic) on 2026-10-05, 2026-10-13 and 2026-10-24. DALIA D2, see the report.

#pragma once

#include "DataStructures/Tour.h"

#include <string>

// Writes `tour` to `outputPath`, creating the folders on the way and
// overwriting the file. Does not check the tour.
//   NAME : <name> / TYPE : TOUR / DIMENSION : <cities> / TOUR_SECTION
//   one city per line, numbered from 1 as in the .tsp file; then -1, then EOF
//   runtime_error if the file cannot be opened
void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name);

// Where TSPsolver writes the tour of `instancePath` solved by `methodName`.
// An output path naming a file is kept as it is, as the subject asks. A folder
// instead (one that exists, or a path ending with /) gets a file named after
// the instance and the method: "out/" with berlin52.tsp and trivial gives
// "out/berlin52-trivial.tour".
std::string tourPath(const std::string& outputPath, const std::string& instancePath,
                     const std::string& methodName);
