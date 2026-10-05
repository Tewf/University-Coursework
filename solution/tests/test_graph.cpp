#include <gtest/gtest.h>

#include "DataStructures/Graph.h"

#include <stdexcept>

namespace {

// The four-city instance of the subject's figure 2: A B C D with
// AB 5, AC 8, AD 6, BC 4, BD 7, CD 3.
Graph figureTwo() {
    Graph graph(4);
    graph.setWeight(0, 1, 5);
    graph.setWeight(0, 2, 8);
    graph.setWeight(0, 3, 6);
    graph.setWeight(1, 2, 4);
    graph.setWeight(1, 3, 7);
    graph.setWeight(2, 3, 3);
    return graph;
}

} // namespace

TEST(Graph, CountsEdgesAndKnowsWhenItIsComplete) {
    Graph graph(3);
    EXPECT_EQ(graph.edgeCount(), 0);
    EXPECT_FALSE(graph.isComplete());
    graph.setWeight(0, 1, 2);
    graph.setWeight(1, 2, 2);
    EXPECT_EQ(graph.edgeCount(), 2);
    graph.setWeight(0, 2, 9);
    EXPECT_TRUE(graph.isComplete());
    EXPECT_TRUE(figureTwo().isComplete());
}

TEST(Graph, EdgesAreUndirectedAndNeverLoops) {
    const Graph graph = figureTwo();
    EXPECT_EQ(graph.weight(1, 3), 7);
    EXPECT_EQ(graph.weight(3, 1), 7);
    EXPECT_TRUE(graph.edgeExists(0, 3));
    EXPECT_FALSE(graph.edgeExists(2, 2));
    EXPECT_EQ(graph.neighbours(2), (std::vector<int>{0, 1, 3}));
}

TEST(Graph, RefusesBadVerticesAndNegativeWeights) {
    Graph graph(2);
    EXPECT_THROW(graph.weight(0, 2), std::invalid_argument);
    EXPECT_THROW(graph.setWeight(-1, 0, 1), std::invalid_argument);
    EXPECT_THROW(graph.setWeight(0, 1, -1), std::invalid_argument);
}

TEST(Graph, InducedSubgraphRenumbersInIncreasingOrder) {
    const Graph graph = figureTwo();
    subset::Subset vertices(0, 4);
    vertices.add(1);
    vertices.add(3);
    const Graph sub = graph.inducedSubgraph(vertices);
    EXPECT_EQ(sub.size(), 2);
    EXPECT_EQ(sub.weight(0, 1), 7); // B-D
    EXPECT_TRUE(sub.isComplete());
}
