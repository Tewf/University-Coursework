// Reading a TSPLIB instance (.tsp) into one lower-triangular distance matrix.
//
// The format is TSPLIB 95 (handout/tsplib95.pdf, section 1). A file is a
// specification part of `KEYWORD : VALUE` lines, the space before the colon
// being optional, then a data part. Only three keywords matter here:
// DIMENSION, the number of cities n; EDGE_WEIGHT_TYPE; and EDGE_WEIGHT_FORMAT.
// The subject asks for every format in the provided archive, which comes to
// two data parts, and nothing more is supported:
//
//   - NODE_COORD_SECTION: one `<index> <x> <y>` line per city, in order.
//     The distance is the one EDGE_WEIGHT_TYPE names, as section 2 of the
//     spec defines it: EUC_2D (2.1), GEO (2.4) or ATT (2.5).
//   - EDGE_WEIGHT_SECTION, with EDGE_WEIGHT_TYPE: EXPLICIT and
//     EDGE_WEIGHT_FORMAT: LOWER_DIAG_ROW: n(n+1)/2 integer weights, row by
//     row, wrapped over lines of any length.
//
// Every distance is an integer, as the spec defines them all; that is what
// the published optimal tour lengths are measured in (issue #1).
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#pragma once

#include <string>
#include <vector>

// Row i holds i + 1 distances: from city i to cities 0, 1, ..., i, the last
// one being 0. Cities are numbered from 0, one less than in the file. Read it
// through distanceBetween(), since the half above the diagonal is not stored.
using DistanceMatrix = std::vector<std::vector<int>>;

// Reads the instance at `instancePath` and returns its distance matrix.
// Throws std::runtime_error when the file cannot be opened, when its format
// is not one of the two above, or when its data part is shorter than
// DIMENSION says.
DistanceMatrix readDistanceMatrix(const std::string& instancePath);

// The distance between cities `a` and `b`, numbered from 0, in either order.
int distanceBetween(const DistanceMatrix& matrix, int a, int b);
