// The small instances the methods' examples are stated on, written once for every test.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#pragma once

#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "DataStructures/Graph/CoordinatesGraph.h"
#include "DistanceFunctions.h"

#include <vector>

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

// burma14.tsp (TSPLIB 95), latitude and longitude as DDD.MM, GEO distance.
// Its published optimum is 3323, reached by the tour of burma14PublishedTour().
inline CoordinatesGraph burma14() {
    const std::vector<City> cities = {
        {16.47, 96.10}, {16.47, 94.44}, {20.09, 92.54}, {22.39, 93.37}, {25.23, 97.24},
        {22.00, 96.05}, {20.47, 97.02}, {17.20, 96.29}, {16.30, 97.38}, {14.05, 98.12},
        {16.53, 97.38}, {21.52, 95.59}, {19.41, 97.13}, {20.09, 94.55}};
    return CoordinatesGraph(cities, geographicalDistance);
}
inline constexpr long long burma14Optimum = 3323;
inline std::vector<int> burma14PublishedTour() {
    return {0, 1, 13, 2, 3, 4, 5, 11, 6, 12, 7, 10, 8, 9};
}

// ulysses16.tsp (TSPLIB 95), GEO distance; its published optimum is 6859.
inline CoordinatesGraph ulysses16() {
    const std::vector<City> cities = {
        {38.24, 20.42}, {39.57, 26.15}, {40.56, 25.32}, {36.26, 23.12}, {33.48, 10.54},
        {37.56, 12.19}, {38.42, 13.11}, {37.52, 20.44}, {41.23, 9.10},  {41.17, 13.05},
        {36.08, -5.21}, {38.47, 15.13}, {38.15, 15.35}, {37.51, 15.17}, {35.49, 14.32},
        {39.36, 19.56}};
    return CoordinatesGraph(cities, geographicalDistance);
}
inline constexpr long long ulysses16Optimum = 6859;
