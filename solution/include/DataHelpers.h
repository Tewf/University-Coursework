// Reading a TSPLIB instance (.tsp) into one lower-triangular distance matrix.
//
// The format is TSPLIB 95 (handout/tsplib95.pdf, section 1). A file is a
// specification part of `KEYWORD : VALUE` lines, the space before the colon
// being optional, then a data part closed by `EOF`. Every file has at least
// NAME, TYPE (always TSP here) and DIMENSION, the number of cities n. The
// subject asks for every format in the provided archive, which comes to two:
//
//   - NODE_COORD_SECTION: one `<index> <x> <y>` line per city, indices from 1,
//     coordinates floating-point. The distance comes from EDGE_WEIGHT_TYPE,
//     whose definitions are in section 2 of the spec: EUC_2D (2.1, rounded to
//     the nearest integer), GEO (2.4, latitude and longitude as DDD.MM) and
//     ATT (2.5, pseudo-Euclidean) all occur in the archive.
//   - EDGE_WEIGHT_SECTION, with EDGE_WEIGHT_TYPE: EXPLICIT and
//     EDGE_WEIGHT_FORMAT: LOWER_DIAG_ROW: integer weights, row by row, each
//     row i holding columns 0..i diagonal included, so n(n+1)/2 numbers
//     spread over lines of any length. A DISPLAY_DATA_SECTION may follow and
//     carries no distances.
//
// The result is an n x n matrix whose entry [i][j] for j <= i is the distance
// between cities i+1 and j+1 (the file counts from 1); entries above the
// diagonal are left at 0, since the distance is symmetric. Which rounding the
// solver works with is still open: https://github.com/Tewf/TSP/issues/1.

#include <fstream>
#include <iostream>
#include <vector>

std::vector<std::vector<float>> getLowerTriangularMatrix(std::string file);

std::vector<std::vector<float>> getNodes(std::string &fileStream);

std::vector<std::vector<float>> getLowerTriangularMatrix(std::vector<std::vector<float>> nodes);

float euclideanDistance(float x1, float y1, float x2, float y2);
