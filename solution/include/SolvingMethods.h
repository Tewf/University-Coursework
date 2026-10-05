// The solving methods TSPsolver offers, under the names its -m flag accepts,
// and the one signature they all share. One header per method sits in
// SolvingMethods/, grouped by nature: Exact/ for methods that return an
// optimal tour, Heuristics/ for methods that return a tour fast.
//
// Adding a method: declare it in a header under SolvingMethods/, implement it
// in the matching src/ file, include the header below and add one row to the
// table in src/SolvingMethods.cpp. Nothing else changes.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05, from the
// placeholder notes of 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"
#include "SolvingMethods/Exact/HeldKarp.h"
#include "SolvingMethods/Heuristics/NearestNeighbour.h"
#include "SolvingMethods/Heuristics/Trivial.h"
#include "SolvingMethods/Heuristics/TwoOpt.h"

#include <string>
#include <vector>

// Every solving method takes the graph of an instance and returns a tour
// that visits each of its cities exactly once (Tour::visitsEveryCityOnce). A
// method that cannot handle the instance throws std::invalid_argument saying
// why; one not implemented yet throws std::logic_error.
using SolvingMethod = Tour (*)(const Graph& graph);

// The method TSPsolver runs when -m is not given. PROVISIONAL: "trivial" until
// a heuristic that scales to the largest instances is in place.
inline const std::string defaultSolvingMethodName = "trivial";

// The names -m accepts, in the order of the table in src/SolvingMethods.cpp;
// "trivial" and "held-karp" are the two the subject requires.
//   for each row of the table: append its name
std::vector<std::string> solvingMethodNames();

// The method called `name`.
//   for each row of the table: if its name == name: return its function
//   otherwise: std::invalid_argument listing solvingMethodNames()
SolvingMethod solvingMethodNamed(const std::string& name);
