// Implements include/InstanceReaderWriter/GraphWriter.h.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include "InstanceReaderWriter/GraphWriter.h"

#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DataStructures/Graph/SubgraphView.h"
#include "DistanceFunctions.h"

#include <filesystem>
#include <fstream>
#include <iomanip>
#include <stdexcept>

std::string storageName(const Graph& graph) {
    // Each storage is tried in turn; the first that matches names the graph.
    if (dynamic_cast<const CoordinatesGraph*>(&graph) != nullptr) {
        return "CoordinatesGraph";
    }
    if (dynamic_cast<const CompleteMatrixGraph*>(&graph) != nullptr) {
        return "CompleteMatrixGraph";
    }
    if (dynamic_cast<const AdjacencyListGraph*>(&graph) != nullptr) {
        return "AdjacencyListGraph";
    }
    if (dynamic_cast<const SubgraphView*>(&graph) != nullptr) {
        return "SubgraphView";
    }
    return "Graph";
}

void writeGraph(const Graph& graph, const std::string& outputPath, const std::string& name) {
    // The name is written between quotes as it is, so it must not hold one.
    if (name.find_first_of("\"\\") != std::string::npos) {
        throw std::invalid_argument("writeGraph: the name holds a quote or a backslash");
    }
    // Create the folders on the way, as writeTour does.
    const std::filesystem::path folder = std::filesystem::path(outputPath).parent_path();
    if (!folder.empty()) {
        std::error_code ignored;
        std::filesystem::create_directories(folder, ignored);
    }
    std::ofstream file(outputPath);
    if (!file) {
        throw std::runtime_error("cannot write " + outputPath);
    }

    const int n = graph.vertexCount();
    file << "{\n";
    file << "  \"name\": \"" << name << "\",\n";
    file << "  \"storage\": \"" << storageName(graph) << "\",\n";
    if (graph.isComplete()) {
        file << "  \"complete\": true,\n";
    } else {
        file << "  \"complete\": false,\n";
    }
    file << "  \"vertexCount\": " << n << ",\n";

    // Only a CoordinatesGraph has coordinates; a matrix instance has none.
    const CoordinatesGraph* cities = dynamic_cast<const CoordinatesGraph*>(&graph);
    if (cities == nullptr) {
        file << "  \"coordinates\": null,\n";
        file << "  \"geographic\": false,\n";
    } else {
        // Ten significant digits keep every coordinate of the archive as written.
        file << std::setprecision(10);
        file << "  \"coordinates\": [";
        for (int u = 0; u < n; u++) {
            if (u > 0) {
                file << ", ";
            }
            const City city = cities->city(u);
            file << "[" << city.x << ", " << city.y << "]";
        }
        file << "],\n";
        if (cities->distanceFunction() == geographicalDistance) {
            file << "  \"geographic\": true,\n";
        } else {
            file << "  \"geographic\": false,\n";
        }
    }

    // The lower triangle: row i holds the weights from i to every j < i, and
    // null where the two are not joined.
    file << "  \"weights\": [";
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            file << ",";
        }
        file << "\n    [";
        for (int j = 0; j < i; j++) {
            if (j > 0) {
                file << ", ";
            }
            if (graph.edgeExists(i, j)) {
                file << graph.weight(i, j);
            } else {
                file << "null";
            }
        }
        file << "]";
    }
    file << "\n  ]\n}\n";
}
