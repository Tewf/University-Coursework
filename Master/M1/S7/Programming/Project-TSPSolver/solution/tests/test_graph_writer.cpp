// The graph file for the visualization page: the four-city example byte for
// byte, the storage's name, coordinates and the GEO flag, an incomplete graph
// with its missing edges as null, and the refusals.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/SubgraphView.h"
#include "DataStructures/Subset.h"
#include "DistanceFunctions.h"
#include "InstanceReaderWriter/GraphWriter.h"

#include <filesystem>
#include <fstream>
#include <sstream>
#include <stdexcept>

namespace {

std::string contentsOf(const std::filesystem::path& path) {
    std::ifstream file(path);
    std::stringstream contents;
    contents << file.rdbuf();
    return contents.str();
}

std::filesystem::path scratchFile(const std::string& name) {
    return std::filesystem::temp_directory_path() / "graph-writer-test" / name;
}

} // namespace

TEST(GraphWriter, WritesTheFourCityExample) {
    CompleteMatrixGraph graph(4);
    graph.addEdge(0, 1, 5);
    graph.addEdge(0, 2, 8);
    graph.addEdge(0, 3, 6);
    graph.addEdge(1, 2, 4);
    graph.addEdge(1, 3, 7);
    graph.addEdge(2, 3, 3);
    const std::filesystem::path path = scratchFile("example.json");
    writeGraph(graph, path.string(), "example");
    EXPECT_EQ(contentsOf(path), "{\n"
                                "  \"name\": \"example\",\n"
                                "  \"storage\": \"CompleteMatrixGraph\",\n"
                                "  \"complete\": true,\n"
                                "  \"vertexCount\": 4,\n"
                                "  \"coordinates\": null,\n"
                                "  \"geographic\": false,\n"
                                "  \"weights\": [\n"
                                "    [],\n"
                                "    [5],\n"
                                "    [8, 4],\n"
                                "    [6, 7, 3]\n"
                                "  ]\n"
                                "}\n");
    std::filesystem::remove_all(path.parent_path());
}

TEST(GraphWriter, WritesPlaneCoordinates) {
    const CoordinatesGraph cities({{0, 0}, {3, 4}}, euclideanDistance);
    const std::filesystem::path path = scratchFile("plane.json");
    writeGraph(cities, path.string(), "plane");
    const std::string contents = contentsOf(path);
    EXPECT_NE(contents.find("\"coordinates\": [[0, 0], [3, 4]],"), std::string::npos);
    EXPECT_NE(contents.find("\"geographic\": false,"), std::string::npos);
    EXPECT_NE(contents.find("    [5]\n"), std::string::npos);
    std::filesystem::remove_all(path.parent_path());
}

TEST(GraphWriter, MarksGeographicCoordinates) {
    const CoordinatesGraph cities({{16.47, 96.10}, {16.47, 94.44}}, geographicalDistance);
    const std::filesystem::path path = scratchFile("geo.json");
    writeGraph(cities, path.string(), "geo");
    const std::string contents = contentsOf(path);
    EXPECT_NE(contents.find("\"coordinates\": [[16.47, 96.1], [16.47, 94.44]],"), std::string::npos);
    EXPECT_NE(contents.find("\"geographic\": true,"), std::string::npos);
    std::filesystem::remove_all(path.parent_path());
}

TEST(GraphWriter, WritesAMissingEdgeAsNull) {
    AdjacencyListGraph threeCitiesOneRoad(3);
    threeCitiesOneRoad.addEdge(1, 0, 7);
    const std::filesystem::path path = scratchFile("incomplete.json");
    writeGraph(threeCitiesOneRoad, path.string(), "incomplete");
    const std::string contents = contentsOf(path);
    EXPECT_NE(contents.find("\"storage\": \"AdjacencyListGraph\","), std::string::npos);
    EXPECT_NE(contents.find("\"complete\": false,"), std::string::npos);
    EXPECT_NE(contents.find("    [7],\n    [null, null]\n"), std::string::npos);
    std::filesystem::remove_all(path.parent_path());
}

TEST(GraphWriter, NamesEachStorage) {
    const CoordinatesGraph cities({{0, 0}, {3, 4}, {0, 4}}, euclideanDistance);
    EXPECT_EQ(storageName(cities), "CoordinatesGraph");
    EXPECT_EQ(storageName(CompleteMatrixGraph(2)), "CompleteMatrixGraph");
    EXPECT_EQ(storageName(AdjacencyListGraph(2)), "AdjacencyListGraph");
    const subset::Subset firstTwo(2, 3); // {0, 1} of {0, 1, 2}
    EXPECT_EQ(storageName(cities.inducedSubgraph(firstTwo)), "SubgraphView");
}

TEST(GraphWriter, RefusesANameThatBreaksTheJson) {
    const CompleteMatrixGraph graph(1);
    EXPECT_THROW(writeGraph(graph, scratchFile("x.json").string(), "a\"b"), std::invalid_argument);
}

TEST(GraphWriter, RefusesAnUnwritablePath) {
    const CompleteMatrixGraph graph(1);
    EXPECT_THROW(writeGraph(graph, "/nonexistent-directory/x.json", "x"), std::runtime_error);
}
