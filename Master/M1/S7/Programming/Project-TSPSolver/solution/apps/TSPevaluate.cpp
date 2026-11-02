// TSPevaluate <instance>... [--held-karp-up-to <n>]
// Runs every method of the table on each instance and prints one CSV row per
// (instance, method): the tour's length and the mean time of one solve, for the
// report's performance evaluation (section 4). Held-Karp runs only up to n cities,
// heldKarpMaxCities() by default. Exit 1 with the reason on stderr.
// Time with the release build: the debug one is unoptimised.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include "InstanceReaderWriter/InstanceReader.h"
#include "SolvingMethods.h"

#include <chrono>
#include <exception>
#include <filesystem>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

namespace {

// A solve shorter than this is repeated until the runs add up to it, so that
// the clock's resolution does not decide the mean. PROVISIONAL.
const double minimumTimedSeconds = 0.2;

// The seconds `solve` takes on `graph`, averaged over enough runs; `runs` and
// `tour` receive the number of runs and the last tour.
double meanSeconds(SolvingMethod solve, const Graph& graph, int& runs, Tour& tour) {
    double total = 0;
    runs = 0;
    while (total < minimumTimedSeconds) {
        const std::chrono::steady_clock::time_point start = std::chrono::steady_clock::now();
        tour = solve(graph);
        const std::chrono::duration<double> elapsed = std::chrono::steady_clock::now() - start;
        total += elapsed.count();
        runs++;
    }
    return total / runs;
}

} // namespace

int main(int argumentCount, char* argumentValues[]) {
    try {
        std::vector<std::string> instances;
        int heldKarpUpTo = heldKarpMaxCities();
        for (int i = 1; i < argumentCount; i++) {
            const std::string word = argumentValues[i];
            if (word == "--held-karp-up-to") {
                if (i + 1 >= argumentCount) {
                    throw std::invalid_argument("--held-karp-up-to needs a number of cities");
                }
                heldKarpUpTo = std::stoi(argumentValues[++i]);
            } else {
                instances.push_back(word);
            }
        }
        if (instances.empty()) {
            throw std::invalid_argument("usage: TSPevaluate <instance>... [--held-karp-up-to <n>]");
        }

        std::cout << "instance,cities,method,length,seconds,runs\n";
        for (const std::string& path : instances) {
            std::unique_ptr<Graph> graph = readGraph(path);
            const int cities = graph->vertexCount();
            const std::string name = std::filesystem::path(path).stem().string();
            for (const std::string& method : solvingMethodNames()) {
                if (method == "held-karp" && cities > heldKarpUpTo) {
                    continue;
                }
                int runs = 0;
                Tour tour;
                const double seconds = meanSeconds(solvingMethodNamed(method), *graph, runs, tour);
                std::cout << name << "," << cities << "," << method << "," << tour.length(*graph) << ","
                          << seconds << "," << runs << std::endl;
            }
        }
    } catch (const std::exception& error) {
        std::cerr << "TSPevaluate: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
