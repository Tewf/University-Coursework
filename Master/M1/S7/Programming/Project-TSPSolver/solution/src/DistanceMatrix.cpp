// The contract is in include/DistanceMatrix.h.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-09-28, from our
// first draft of the reader.

#include "DistanceMatrix.h"

int distanceBetween(const DistanceMatrix& matrix, int a, int b) {
    if (a >= b) {
        return matrix[a][b];
    }
    return matrix[b][a];
}
