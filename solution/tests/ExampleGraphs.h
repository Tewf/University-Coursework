// The small instances the methods' examples are stated on, written once for every test.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph/CompleteMatrixGraph.h"

// The four-city instance of the subject's figure 2: A B C D with
// AB 5, AC 8, AD 6, BC 4, BD 7, CD 3. Its optimum is A B C D, 18.
inline CompleteMatrixGraph figureTwo() {
    CompleteMatrixGraph graph(4);
    graph.addEdge(0, 1, 5);
    graph.addEdge(0, 2, 8);
    graph.addEdge(0, 3, 6);
    graph.addEdge(1, 2, 4);
    graph.addEdge(1, 3, 7);
    graph.addEdge(2, 3, 3);
    return graph;
}

// Five cities on a grid, at (0,0) (1,2) (2,1) (4,0) (1,4), with the Manhattan
// distance, so the triangle inequality holds. Picked so that the methods
// differ: the optimum is 16 (by enumeration of the 24 tours), greedy edge
// gives 18, nearest neighbour 20, and cities 1 and 2 tie at 3 from city 0.
inline CompleteMatrixGraph fiveGridCities() {
    const int weights[5][5] = {
        {0, 3, 3, 4, 5},
        {3, 0, 2, 5, 2},
        {3, 2, 0, 3, 4},
        {4, 5, 3, 0, 7},
        {5, 2, 4, 7, 0},
    };
    CompleteMatrixGraph graph(5);
    for (int u = 0; u < 5; u++) {
        for (int v = u + 1; v < 5; v++) {
            graph.addEdge(u, v, weights[u][v]);
        }
    }
    return graph;
}

// The optimum of fiveGridCities(), for the "never below the optimum" checks.
inline constexpr long long fiveGridCitiesOptimum = 16;
