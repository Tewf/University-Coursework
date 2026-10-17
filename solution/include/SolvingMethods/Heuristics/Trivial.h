// The trivial method (subject, 2.4.1): the cities in index order, so the chain
// from .tsp to .tour can be checked before any real method exists.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// The tour 0, 1, ..., n-1; no attempt to be short.
//   if not graph.isComplete(): std::invalid_argument
//   tour = empty
//   for city in 0 .. n-1: tour.append(city)
//   return tour
Tour solveTrivial(const Graph& graph);
