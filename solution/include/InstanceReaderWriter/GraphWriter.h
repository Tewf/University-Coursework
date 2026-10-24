// Writes a Graph as one JSON object, for the visualization page: the class
// that holds it, whether it is complete, and every weight. Nothing else: the
// page places the cities from the weights, and they can be moved by hand.
// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph.h"

#include <string>

// The name of the class that holds `graph`: CoordinatesGraph,
// CompleteMatrixGraph, AdjacencyListGraph or SubgraphView; "Graph" for any
// other storage.
std::string storageName(const Graph& graph);

// Writes `graph` to `outputPath` as JSON, creating the folders on the way and
// overwriting the file. `name` is the instance's name.
//   invalid_argument if `name` holds a quote or a backslash
//   runtime_error if the file cannot be opened
//   { "name": <name>,
//     "storage": storageName(graph),
//     "complete": graph.isComplete(),
//     "vertexCount": n,
//     "weights": [[], [w(1,0)], [w(2,0), w(2,1)], ...] }
//   row i of "weights" holds weight(i, j) for every j < i, or null where i
//   and j are not joined: the lower triangle
void writeGraph(const Graph& graph, const std::string& outputPath, const std::string& name);
