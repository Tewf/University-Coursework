// Graph and its storages on the four-city example: edges, copies, views, refusals.
// Generated with Claude Code (Anthropic) on 2026-10-05, 2026-10-06 and 2026-10-24. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/SubgraphView.h"

#include <stdexcept>

namespace {

// The four-city instance of the subject's figure 2: A B C D with
// AB 5, AC 8, AD 6, BC 4, BD 7, CD 3.
CompleteMatrixGraph figureTwo() {
    CompleteMatrixGraph graph(4);
    graph.addEdge(0, 1, 5);
    graph.addEdge(0, 2, 8);
    graph.addEdge(0, 3, 6);
    graph.addEdge(1, 2, 4);
    graph.addEdge(1, 3, 7);
    graph.addEdge(2, 3, 3);
    return graph;
}

} // namespace

TEST(AdjacencyListGraph, AddsAndRemovesEdgesOfAnyGraph) {
    AdjacencyListGraph graph(3);
    EXPECT_EQ(graph.edgeCount(), 0);
    EXPECT_FALSE(graph.isComplete());
    graph.addEdge(0, 1, 2);
    graph.addEdge(2, 1, 9);
    EXPECT_EQ(graph.edgeCount(), 2);
    EXPECT_TRUE(graph.edgeExists(1, 0));
    EXPECT_EQ(graph.weight(1, 2), 9);
    EXPECT_EQ(graph.neighbours(1), (std::vector<int>{0, 2}));
    EXPECT_THROW(graph.weight(0, 2), std::invalid_argument);
    graph.addEdge(0, 1, 7); // changes the weight, adds nothing
    EXPECT_EQ(graph.weight(0, 1), 7);
    EXPECT_EQ(graph.edgeCount(), 2);
    graph.addEdge(0, 2, 1);
    EXPECT_TRUE(graph.isComplete());
    graph.removeEdge(0, 1);
    EXPECT_FALSE(graph.edgeExists(0, 1));
    EXPECT_FALSE(graph.isComplete());
    EXPECT_EQ(graph.addVertex(), 3);
    EXPECT_EQ(graph.vertexCount(), 4);
    EXPECT_THROW(graph.addEdge(0, 0, 1), std::invalid_argument);
    EXPECT_THROW(graph.addEdge(0, 1, -1), std::invalid_argument);
    EXPECT_THROW(graph.addEdge(0, 4, 1), std::invalid_argument);
}

TEST(CompleteGraph, IsCompleteWithoutCountingAndKeepsItsEdges) {
    CompleteMatrixGraph graph = figureTwo();
    EXPECT_TRUE(graph.isComplete());
    EXPECT_EQ(graph.edgeCount(), 6);
    EXPECT_TRUE(graph.edgeExists(0, 3));
    EXPECT_FALSE(graph.edgeExists(2, 2));
    EXPECT_EQ(graph.neighbours(2), (std::vector<int>{0, 1, 3}));
    EXPECT_THROW(graph.removeEdge(0, 1), std::logic_error);
    EXPECT_THROW(graph.addVertex(), std::logic_error);
    EXPECT_TRUE(graph.isComplete());
}

TEST(CompleteMatrixGraph, WeightsAreUndirectedAndChecked) {
    CompleteMatrixGraph graph = figureTwo();
    EXPECT_EQ(graph.weight(1, 3), 7);
    EXPECT_EQ(graph.weight(3, 1), 7);
    EXPECT_THROW(graph.weight(2, 2), std::invalid_argument);
    EXPECT_THROW(graph.weight(0, 4), std::invalid_argument);
    EXPECT_THROW(graph.addEdge(0, 1, -1), std::invalid_argument);
}

TEST(CompleteMatrixGraph, AddsAVertexJoinedToEveryOther) {
    CompleteMatrixGraph graph = figureTwo();
    EXPECT_THROW(graph.addVertex({1, 2}), std::invalid_argument);
    EXPECT_EQ(graph.addVertex({1, 2, 3, 4}), 4);
    EXPECT_EQ(graph.vertexCount(), 5);
    EXPECT_EQ(graph.weight(4, 2), 3);
    EXPECT_EQ(graph.weight(0, 1), 5); // the old weights did not move
    EXPECT_TRUE(graph.isComplete());
}

TEST(CoordinatesGraph, ComputesWeightsOnDemand) {
    CoordinatesGraph graph({{0, 0}, {3, 4}, {0, 4}}, euclideanDistance);
    EXPECT_EQ(graph.vertexCount(), 3);
    EXPECT_EQ(graph.weight(0, 1), 5);
    EXPECT_EQ(graph.weight(2, 1), 3);
    EXPECT_THROW(graph.weight(1, 1), std::invalid_argument);
    EXPECT_EQ(graph.city(1).x, 3);
    EXPECT_THROW(graph.addEdge(0, 1, 9), std::logic_error);
    EXPECT_EQ(graph.addCity({6, 8}), 3);
    EXPECT_EQ(graph.weight(0, 3), 10);
    EXPECT_THROW(CoordinatesGraph({{0, 0}}, nullptr), std::invalid_argument);
}

TEST(CoordinatesGraph, SaysWhichDistanceItComputes) {
    const CoordinatesGraph cities({{16.47, 96.10}, {16.47, 94.44}}, geographicalDistance);
    EXPECT_TRUE(cities.distanceFunction() == geographicalDistance);
    EXPECT_FALSE(cities.distanceFunction() == euclideanDistance);
}

TEST(Graph, CopiesAcrossStorages) {
    const CoordinatesGraph cities({{0, 0}, {3, 4}, {0, 4}}, euclideanDistance);
    const CompleteMatrixGraph matrix(cities);
    const AdjacencyListGraph list(cities);
    const std::unique_ptr<Graph> clone = cities.copy();
    EXPECT_NE(dynamic_cast<CoordinatesGraph*>(clone.get()), nullptr);
    for (int u = 0; u < 3; u++) {
        for (int v = 0; v < 3; v++) {
            if (u != v) {
                EXPECT_EQ(matrix.weight(u, v), cities.weight(u, v));
                EXPECT_EQ(list.weight(u, v), cities.weight(u, v));
                EXPECT_EQ(clone->weight(u, v), cities.weight(u, v));
            }
        }
    }
    AdjacencyListGraph incomplete(3);
    incomplete.addEdge(0, 1, 1);
    EXPECT_THROW(CompleteMatrixGraph{incomplete}, std::invalid_argument);
}

TEST(SubgraphView, RenumbersInIncreasingOrderWithoutCopying) {
    const CompleteMatrixGraph graph = figureTwo();
    subset::Subset vertices(0, 4);
    vertices.add(1);
    vertices.add(3);
    const SubgraphView sub = graph.inducedSubgraph(vertices);
    EXPECT_EQ(sub.vertexCount(), 2);
    EXPECT_EQ(sub.weight(0, 1), 7); // B-D
    EXPECT_EQ(sub.originalVertex(1), 3);
    EXPECT_TRUE(sub.isComplete());
    EXPECT_THROW(sub.weight(0, 2), std::invalid_argument);
    EXPECT_EQ(sub.copy()->weight(1, 0), 7);
}

TEST(SubgraphView, FollowsAnIncompleteParent) {
    AdjacencyListGraph graph(4);
    graph.addEdge(0, 2, 1);
    graph.addEdge(2, 3, 1);
    subset::Subset vertices(0, 4);
    vertices.add(0);
    vertices.add(2);
    vertices.add(3);
    const SubgraphView sub = graph.inducedSubgraph(vertices);
    EXPECT_EQ(sub.edgeCount(), 2);
    EXPECT_FALSE(sub.isComplete());
    EXPECT_EQ(sub.neighbours(1), (std::vector<int>{0, 2}));
}
