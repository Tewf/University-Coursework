// TSPmethods <city_count>: prints, as JSON, what the visualization page shows
// about each method for an instance of that many cities. An extra: the subject
// does not ask for it. Exit 1 with the reason on stderr.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#include "SolvingMethods/MethodDescriptions.h"

#include <exception>
#include <iostream>
#include <stdexcept>
#include <string>

int main(int argumentCount, char* argumentValues[]) {
    try {
        if (argumentCount != 2) {
            throw std::invalid_argument("usage: TSPmethods <city_count>");
        }
        const int cityCount = std::stoi(argumentValues[1]);
        if (cityCount < 1) {
            throw std::invalid_argument("the city count must be at least 1");
        }
        std::cout << methodDescriptionsJson(cityCount);
    } catch (const std::exception& error) {
        std::cerr << "TSPmethods: " << error.what() << "\n";
        return 1;
    }
    return 0;
}
