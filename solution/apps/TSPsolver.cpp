/*
Main executable entry point for the TSP Solver.
Syntax: ./build/TSPsolver <instance_path> <output_path> [-m <method>]
Loads the .tsp instance, computes the route via the specified method, 
and exports a standard .tour solution file.
Returns exit code 1 if parsing, file I/O, or method lookup fails.
*/
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1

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

struct Arguments {
    std::string instancePath;
    std::string outputPath;
    std::string methodName = defaultSolvingMethodName;
};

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
        writeTour(tour, arguments.outputPath, std::filesystem::path(arguments.outputPath).filename().string());
        std::cout << arguments.methodName << ": " << graph->vertexCount() << " cities, tour length "
                  << tour.length(*graph) << ", written to " << arguments.outputPath << "\n";
    } catch (const std::exception& error) {
        std::cerr << "TSPsolver: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
