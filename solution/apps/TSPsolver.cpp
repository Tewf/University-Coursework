// The TSPsolver program, as the subject specifies it (section 2.1):
//
//     TSPsolver <instance_path> <output_path> [-m <method>]
//
// Reads the instance, solves it with the method named by -m (or the default,
// SolvingMethods.h), writes the tour to the output file in TOUR format, and
// prints the method and the tour length. Exit status 1, with the reason on
// stderr, when the arguments, the instance or the method are not usable.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05, from the reader-only main of 2026-10-04.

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
        writeTour(tour, arguments.outputPath, std::filesystem::path(arguments.outputPath).filename().string());
        std::cout << arguments.methodName << ": " << graph->vertexCount() << " cities, tour length "
                  << tour.length(*graph) << ", written to " << arguments.outputPath << "\n";
    } catch (const std::exception& error) {
        std::cerr << "TSPsolver: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
