// Reads a TSPLIB 95 .tsp file into a Graph. Two data parts are supported, the two
// of the provided archive: NODE_COORD_SECTION and EDGE_WEIGHT_SECTION (LOWER_DIAG_ROW).
// AI-assisted with Claude Code (Anthropic) on 2026-09-28. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"

#include <memory>
#include <string>

// The graph of the instance at `instancePath`, in the storage that fits the
// file; the concrete class is only known once the file is read.
//   open the file (std::runtime_error if it cannot be)
//   read the KEYWORD : VALUE lines up to the data section, keeping DIMENSION,
//     EDGE_WEIGHT_TYPE and EDGE_WEIGHT_FORMAT
//   EDGE_WEIGHT_SECTION, LOWER_DIAG_ROW: n(n+1)/2 ints into a CompleteMatrixGraph
//   NODE_COORD_SECTION: n "index x y" lines into a CoordinatesGraph with the
//     function EDGE_WEIGHT_TYPE names, EUC_2D when the entry is absent
//   anything else, or fewer numbers than DIMENSION needs: std::runtime_error
std::unique_ptr<Graph> readGraph(const std::string& instancePath);
