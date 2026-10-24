// TSPgraph <instance_path> <output_path>: reads the instance as TSPsolver does
// and writes its graph as JSON, for the visualization page. An extra: the
// subject does not ask for it. Exit 1 with the reason on stderr.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include "InstanceReaderWriter/GraphWriter.h"
#include "InstanceReaderWriter/InstanceReader.h"

#include <exception>
#include <filesystem>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>

int main(int argumentCount, char* argumentValues[]) {
    try {
        if (argumentCount != 3) {
            throw std::invalid_argument("usage: TSPgraph <instance_path> <output_path>");
        }
        const std::string instancePath = argumentValues[1];
        const std::string outputPath = argumentValues[2];
        std::unique_ptr<Graph> graph = readGraph(instancePath);
        // The instance's name is its file name without .tsp: berlin52.
        const std::string name = std::filesystem::path(instancePath).stem().string();
        writeGraph(*graph, outputPath, name);
        // Which class holds the graph, and whether it is complete, as the file says.
        std::string completeness = "not complete";
        if (graph->isComplete()) {
            completeness = "complete";
        }
        std::cout << name << ": " << storageName(*graph) << ", " << completeness << ", "
                  << graph->vertexCount() << " cities, graph written to " << outputPath << "\n";
    } catch (const std::exception& error) {
        std::cerr << "TSPgraph: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
