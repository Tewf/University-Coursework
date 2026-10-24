// TSPsolver <instance_path> <output_path> [-m <method>]  (subject, section 2.1)
// Reads the instance, solves it, writes the tour; exit 1 with the reason on stderr.
// An extra: a folder as <output_path> gets <instance>-<method>.tour in it.
// AI-assisted with Claude Code (Anthropic) on 2026-10-04, 2026-10-05 and 2026-10-24. DALIA D2, see the report.

#include "InstanceReaderWriter/InstanceReader.h"
#include "InstanceReaderWriter/TourWriter.h"
#include "SolvingMethods.h"

#include <exception>
#include <filesystem>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

namespace {

// What the command line asked for.
struct Arguments {
    std::string instancePath;
    std::string outputPath;
    std::string methodName = defaultSolvingMethodName;
};

// Parses the two positional arguments and the optional -m, in any order.
// Throws std::invalid_argument with the usage line on anything else.
Arguments parseArguments(const std::vector<std::string>& words) {
    const std::string usage = "usage: TSPsolver <instance_path> <output_path> [-m <method>]";
    Arguments arguments;
    std::vector<std::string> positional;
    for (std::size_t i = 0; i < words.size(); i++) {
        if (words[i] == "-m") {
            if (i + 1 >= words.size()) {
                throw std::invalid_argument("-m needs a method name\n" + usage);
            }
            arguments.methodName = words[++i];
        } else {
            positional.push_back(words[i]);
        }
    }
    if (positional.size() != 2) {
        throw std::invalid_argument(usage);
    }
    arguments.instancePath = positional[0];
    arguments.outputPath = positional[1];
    return arguments;
}

} // namespace

int main(int argumentCount, char* argumentValues[]) {
    try {
        Arguments arguments =
            parseArguments(std::vector<std::string>(argumentValues + 1, argumentValues + argumentCount));
        SolvingMethod solve = solvingMethodNamed(arguments.methodName);
        std::unique_ptr<Graph> graph = readGraph(arguments.instancePath);
        Tour tour = solve(*graph);
        const std::string outputPath = tourPath(arguments.outputPath, arguments.instancePath, arguments.methodName);
        writeTour(tour, outputPath, std::filesystem::path(outputPath).filename().string());
        std::cout << arguments.methodName << ": " << graph->vertexCount() << " cities, tour length "
                  << tour.length(*graph) << ", written to " << outputPath << "\n";
    } catch (const std::exception& error) {
        std::cerr << "TSPsolver: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
