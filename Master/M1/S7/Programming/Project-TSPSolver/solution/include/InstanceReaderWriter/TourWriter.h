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
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05; missing folders created with Claude Opus 5.5 on 2026-10-13.

#pragma once

#include "DataStructures/Tour.h"

#include <string>

// Writes `tour` to `outputPath` in the format above, with `name` on the NAME
// line, overwriting any existing file and creating the folders that lead to
// it. Does not check the tour is valid.
//   create the missing folders of outputPath (a failure surfaces at the open)
//   open outputPath for writing (std::runtime_error if it cannot be)
//   write the three specification lines, DIMENSION = number of cities in tour
//   write TOUR_SECTION, then each city + 1 on its own line (.tsp numbering)
//   write -1, then EOF
void writeTour(const Tour& tour, const std::string& outputPath, const std::string& name);
