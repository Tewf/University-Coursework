// Reading a TSPLIB instance (.tsp) into a Graph.
//
// The format is TSPLIB 95 (handout/tsplib95.pdf, section 1). A file is a
// specification part of `KEYWORD : VALUE` lines, the space before the colon
// being optional, then a data part. Only three keywords matter here:
// DIMENSION, the number of cities n; EDGE_WEIGHT_TYPE; and EDGE_WEIGHT_FORMAT.
// The subject asks for every format in the provided archive, which comes to
// two data parts, and nothing more is supported:
//
//   - NODE_COORD_SECTION: one `<index> <x> <y>` line per city, in order.
//     The distance is the one EDGE_WEIGHT_TYPE names: EUC_2D, GEO or ATT,
//     computed by DistanceFunctions.h.
//   - EDGE_WEIGHT_SECTION, with EDGE_WEIGHT_TYPE: EXPLICIT and
//     EDGE_WEIGHT_FORMAT: LOWER_DIAG_ROW: n(n+1)/2 integer weights, row by
//     row, wrapped over lines of any length.
//
// Human-written, AI-augmented (DALIA D2) with Claude Opus 5.5 (Anthropic) on
// 2026-09-28, from our first draft of the reader.

#pragma once

#include "DataStructures/Graph.h"

#include <memory>
#include <string>

// Reads the instance at `instancePath` and returns its graph: one vertex per
// city, the distance as the weight of every edge, in the cheapest storage
// for the file. Owned by the caller through the pointer, since the concrete
// class is only known once the file is read.
//   open the file (std::runtime_error if it cannot be)
//   read lines until a data section keyword, keeping DIMENSION,
//     EDGE_WEIGHT_TYPE and EDGE_WEIGHT_FORMAT ("KEY: V" and "KEY : V" alike)
//   EDGE_WEIGHT_SECTION with LOWER_DIAG_ROW: read n(n+1)/2 ints row by row
//     into a CompleteMatrixGraph (the weights are given, nothing can recompute them)
//   NODE_COORD_SECTION: read n "index x y" lines into a CoordinatesGraph with
//     the function EDGE_WEIGHT_TYPE names (O(n) space; distances on demand)
//   anything else, or fewer numbers than DIMENSION needs: std::runtime_error
std::unique_ptr<Graph> readGraph(const std::string& instancePath);
