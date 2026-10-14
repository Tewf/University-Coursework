// The trivial method of the subject (section 2.4.1): the cities in index
// order, so that the whole chain from instance file to tour file can be
// checked before any real method exists.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05.

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// The tour 0, 1, ..., n-1 over the n cities of `graph`. Makes no attempt to
// be short.
//   if not graph.isComplete(): std::invalid_argument
//   tour = empty
//   for city in 0 .. n-1: tour.append(city)
//   return tour
Tour solveTrivial(const Graph& graph);
