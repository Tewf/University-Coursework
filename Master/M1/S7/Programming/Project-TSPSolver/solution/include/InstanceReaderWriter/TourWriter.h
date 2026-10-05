// Writing a Tour to the solution file the subject specifies (section 2.3):
//
//   NAME : <name>
//   TYPE : TOUR
//   DIMENSION : <number of cities>
//   TOUR_SECTION
//   <one city per line, numbered from 1 as in the .tsp file>
//   -1
//   EOF
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#pragma once

#include "DataStructures/Tour.h"

#include <string>

// Writes `tour` to `outputPath` in the format above, with `name` on the NAME
// line, overwriting any existing file. Cities are written one more than
// their index, back in the .tsp file's numbering. Throws std::runtime_error
// when the file cannot be opened for writing; does not check the tour is valid.
void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name);
