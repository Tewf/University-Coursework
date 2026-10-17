// centralized routing registry for managing command-line accessible tsp resolution algorithms.
// human-written, ai-augmented (dalia d2) with claude fable 5.1

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"
#include "SolvingMethods/Exact/HeldKarp.h"
#include "SolvingMethods/Heuristics/Trivial.h"

#include <string>
#include <vector>

// unified function pointer signature that all solver implementations must adhere to
using SolvingMethod = Tour (*)(const Graph& graph);

// default fallback algorithm executed by the application driver when the -m flag is omitted
inline const std::string defaultSolvingMethodName = "trivial";

// gathers all currently registered solving method labels as string identifiers
std::vector<std::string> solvingMethodNames();

// resolves a text label into a concrete algorithm function pointer; throws std::invalid_argument on lookup miss
SolvingMethod solvingMethodNamed(const std::string& name);
