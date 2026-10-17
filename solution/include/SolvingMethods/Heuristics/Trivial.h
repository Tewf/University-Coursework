// baseline placeholder solver visiting cities sequentially in index order.
// human-written, ai-augmented (dalia d2) with claude fable 5.1

#pragma once

#include "DataStructures/Graph.h"
#include "DataStructures/Tour.h"

// returns a standard unoptimized tour visiting nodes from 0 to n-1 sequentially; throws std::invalid_argument if the graph layout is incomplete
Tour solveTrivial(const Graph& graph);
