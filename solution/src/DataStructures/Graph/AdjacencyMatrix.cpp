// Implements include/DataStructures/Graph/AdjacencyMatrix.h.
// AI-assisted with Claude Code (Anthropic) on 2026-09-28 and 2026-10-05. DALIA D2, see the report.

#include "DataStructures/Graph/AdjacencyMatrix.h"

AdjacencyMatrix::AdjacencyMatrix(int vertexCount) {
    numberOfVertices = vertexCount;
    std::size_t n = static_cast<std::size_t>(vertexCount);
    lowerTriangle.resize(n * (n + 1) / 2);
}

int AdjacencyMatrix::vertexCount() const {
    return numberOfVertices;
}

void AdjacencyMatrix::addRow() {
    numberOfVertices++;
    lowerTriangle.resize(lowerTriangle.size() + static_cast<std::size_t>(numberOfVertices), 0);
}

std::size_t AdjacencyMatrix::positionOf(int row, int column) const {
    std::size_t i = static_cast<std::size_t>(row);
    std::size_t j = static_cast<std::size_t>(column);
    return i * (i + 1) / 2 + j;
}

void AdjacencyMatrix::setWeight(int a, int b, int weight) {
    if (a >= b) {
        lowerTriangle.at(positionOf(a, b)) = weight;
    } else {
        lowerTriangle.at(positionOf(b, a)) = weight;
    }
}

int AdjacencyMatrix::weight(int a, int b) const {
    if (a >= b) {
        return lowerTriangle[positionOf(a, b)];
    }
    return lowerTriangle[positionOf(b, a)];
}
