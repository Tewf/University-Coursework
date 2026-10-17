// parsing interface to read standard tsplib format files into specific concrete graph data structures.
// human-written, ai-augmented (dalia d2) with claude opus 5.5

#pragma once

#include "DataStructures/Graph.h"
#include <memory>
#include <string>

// reads a .tsp instance file, dynamically instantiating either a matrix-backed or coordinate-backed graph representation; throws std::runtime_error on parsing or i/o failures
std::unique_ptr<Graph> readGraph(const std::string& instancePath);
