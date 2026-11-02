// The methods -m accepts and the signature they share. To add one: a header under
// SolvingMethods/, its .cpp, its #include here and one row in the table of src/SolvingMethods.cpp.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-11-02. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"
#include "SolvingMethods/Exact/HeldKarp.h"
#include "SolvingMethods/Heuristics/FurthestPairInsertion.h"
#include "SolvingMethods/Heuristics/GreedyEdge.h"
#include "SolvingMethods/Heuristics/NearestNeighbour.h"
#include "SolvingMethods/Heuristics/RandomTour.h"
#include "SolvingMethods/Heuristics/Trivial.h"

#include <string>
#include <vector>

// A method takes a complete graph (invalid_argument otherwise) and returns a
// tour visiting each city once. Cannot handle the instance: invalid_argument
// saying why; not implemented yet: logic_error.
using SolvingMethod = Tour (*)(const Graph& graph);

// The method run when -m is not given: our heuristic, O(n^2), which runs on
// every instance and stayed within 12.8% of the published optima when measured.
inline const std::string defaultSolvingMethodName = "furthest-pair-insertion";

// The names -m accepts, in the order of the table in src/SolvingMethods.cpp.
//   for each row of the table: append its name
std::vector<std::string> solvingMethodNames();

// The method called `name`.
//   for each row of the table: if its name == name: return its function
//   otherwise: std::invalid_argument listing solvingMethodNames()
SolvingMethod solvingMethodNamed(const std::string& name);
