// The reader on the two data layouts, the default distance, and what it refuses.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05, 2026-10-06 and 2026-10-18. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "InstanceReaderWriter/InstanceReader.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"

#include <filesystem>
#include <fstream>
#include <memory>
#include <stdexcept>

namespace {

// Writes `text` to a file in the temporary directory and returns its path.
std::string temporaryInstance(const std::string& name, const std::string& text) {
    const std::filesystem::path path = std::filesystem::temp_directory_path() / name;
    std::ofstream(path) << text;
    return path.string();
}

} // namespace

TEST(InstanceReader, ReadsALowerDiagonalRowMatrix) {
    const std::string path = temporaryInstance("lower.tsp", "NAME: lower\n"
                                                            "TYPE: TSP\n"
                                                            "DIMENSION: 3\n"
                                                            "EDGE_WEIGHT_TYPE: EXPLICIT\n"
                                                            "EDGE_WEIGHT_FORMAT: LOWER_DIAG_ROW\n"
                                                            "EDGE_WEIGHT_SECTION\n"
                                                            "0 5 0\n"
                                                            "8 4 0\n"
                                                            "EOF\n");
    const std::unique_ptr<Graph> graph = readGraph(path);
    EXPECT_NE(dynamic_cast<CompleteMatrixGraph*>(graph.get()), nullptr);
    EXPECT_EQ(graph->vertexCount(), 3);
    EXPECT_EQ(graph->weight(0, 1), 5);
    EXPECT_EQ(graph->weight(2, 0), 8);
    EXPECT_EQ(graph->weight(1, 2), 4);
}

TEST(InstanceReader, ComputesEuclideanDistancesFromCoordinates) {
    const std::string path = temporaryInstance("coord.tsp", "NAME : coord\n"
                                                            "TYPE : TSP\n"
                                                            "DIMENSION : 3\n"
                                                            "EDGE_WEIGHT_TYPE : EUC_2D\n"
                                                            "NODE_COORD_SECTION\n"
                                                            "1 0 0\n"
                                                            "2 3 4\n"
                                                            "3 0 4\n"
                                                            "EOF\n");
    const std::unique_ptr<Graph> graph = readGraph(path);
    EXPECT_NE(dynamic_cast<CoordinatesGraph*>(graph.get()), nullptr);
    EXPECT_EQ(graph->weight(0, 1), 5);
    EXPECT_EQ(graph->weight(0, 2), 4);
    EXPECT_EQ(graph->weight(1, 2), 3);
    EXPECT_THROW(graph->weight(2, 2), std::invalid_argument);
}

TEST(InstanceReader, DefaultsToEuclideanWithoutAWeightType) {
    const std::string path = temporaryInstance("default.tsp", "NAME : default\n"
                                                              "TYPE : TSP\n"
                                                              "DIMENSION : 2\n"
                                                              "NODE_COORD_SECTION\n"
                                                              "1 0 0\n"
                                                              "2 3 4\n"
                                                              "EOF\n");
    EXPECT_EQ(readGraph(path)->weight(0, 1), 5);
}

TEST(InstanceReader, RejectsMissingFilesAndShortData) {
    EXPECT_THROW(readGraph("/nonexistent/instance.tsp"), std::runtime_error);
    const std::string path = temporaryInstance("short.tsp", "DIMENSION: 3\n"
                                                            "EDGE_WEIGHT_FORMAT: LOWER_DIAG_ROW\n"
                                                            "EDGE_WEIGHT_SECTION\n"
                                                            "0 5 0\n"
                                                            "EOF\n");
    EXPECT_THROW(readGraph(path), std::runtime_error);
}
