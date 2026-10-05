#include <gtest/gtest.h>

#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/MatrixGraph.h"
#include "DataStructures/Graph/SubgraphView.h"

#include <stdexcept>

namespace {

// The four-city instance of the subject's figure 2: A B C D with
// AB 5, AC 8, AD 6, BC 4, BD 7, CD 3.
MatrixGraph figureTwo() {
    MatrixGraph graph(4);
    graph.setWeight(0, 1, 5);
    graph.setWeight(0, 2, 8);
    graph.setWeight(0, 3, 6);
    graph.setWeight(1, 2, 4);
    graph.setWeight(1, 3, 7);
    graph.setWeight(2, 3, 3);
    return graph;
}

} // namespace

TEST(Graph, EdgesAreThoseOfACompleteGraph) {
    const MatrixGraph graph = figureTwo();
    EXPECT_EQ(graph.edgeCount(), 6);
    EXPECT_TRUE(graph.edgeExists(0, 3));
    EXPECT_FALSE(graph.edgeExists(2, 2));
    EXPECT_EQ(graph.neighbours(2), (std::vector<int>{0, 1, 3}));
    EXPECT_THROW(graph.neighbours(4), std::invalid_argument);
}

TEST(MatrixGraph, WeightsAreUndirectedAndChecked) {
    MatrixGraph graph = figureTwo();
    EXPECT_EQ(graph.weight(1, 3), 7);
    EXPECT_EQ(graph.weight(3, 1), 7);
    EXPECT_EQ(graph.weight(2, 2), 0);
    EXPECT_THROW(graph.weight(0, 4), std::invalid_argument);
    EXPECT_THROW(graph.setWeight(-1, 0, 1), std::invalid_argument);
    EXPECT_THROW(graph.setWeight(0, 1, -1), std::invalid_argument);
}

TEST(CoordinatesGraph, ComputesWeightsOnDemand) {
    const CoordinatesGraph graph({{0, 0}, {3, 4}, {0, 4}}, euclideanDistance);
    EXPECT_EQ(graph.size(), 3);
    EXPECT_EQ(graph.weight(0, 1), 5);
    EXPECT_EQ(graph.weight(1, 0), 5);
    EXPECT_EQ(graph.weight(2, 1), 3);
    EXPECT_EQ(graph.weight(1, 1), 0);
    EXPECT_EQ(graph.city(1).x, 3);
    EXPECT_THROW(CoordinatesGraph({{0, 0}}, nullptr), std::invalid_argument);
}

TEST(MatrixGraph, CopiesAnyGraphsWeights) {
    const CoordinatesGraph cities({{0, 0}, {3, 4}, {0, 4}}, euclideanDistance);
    const MatrixGraph copy(cities);
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            EXPECT_EQ(copy.weight(i, j), cities.weight(i, j));
        }
    }
}

TEST(SubgraphView, RenumbersInIncreasingOrderWithoutCopying) {
    const MatrixGraph graph = figureTwo();
    subset::Subset vertices(0, 4);
    vertices.add(1);
    vertices.add(3);
    const SubgraphView sub = graph.inducedSubgraph(vertices);
    EXPECT_EQ(sub.size(), 2);
    EXPECT_EQ(sub.weight(0, 1), 7); // B-D
    EXPECT_EQ(sub.originalVertex(1), 3);
    EXPECT_EQ(sub.edgeCount(), 1);
    EXPECT_THROW(sub.weight(0, 2), std::invalid_argument);
}
