// The TSPsolver program: reads one instance and reports what it read.
//
//     TSPsolver INSTANCE.tsp
//
// No solving method exists yet, so for now it only proves the reader runs on
// a real file: it prints the number of cities and the distance from the first
// city to the second. The output path and the method flag the subject asks
// for come with the first solver.
//
// AI use: written with Claude Opus 5.5 (Anthropic) on 2026-10-04.

#include "InstanceReaderWriter/InstanceReader.h"

#include <exception>
#include <iostream>

int main(int argumentCount, char* arguments[]) {
    if (argumentCount != 2) {
        std::cerr << "usage: " << arguments[0] << " INSTANCE.tsp\n";
        return 1;
    }

    try {
        DistanceMatrix matrix = readDistanceMatrix(arguments[1]);
        std::cout << arguments[1] << ": " << matrix.cityCount() << " cities\n";
        if (matrix.cityCount() >= 2) {
            std::cout << "distance(0, 1) = " << matrix.distance(0, 1) << "\n";
        }
    } catch (const std::exception& error) {
        std::cerr << arguments[1] << ": " << error.what() << "\n";
        return 1;
    }
    return 0;
}
