// Every method of the table against the optimum found by trying every tour, on
// random small instances: Held-Karp equals it, every other method is a tour
// from city 0 never below it. The properties of the methods' headers.
// Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "SolvingMethods.h"

#include <algorithm>
#include <cstdlib>
#include <random>
#include <string>
#include <vector>

namespace {

// n cities at random points of a 20 x 20 grid, with the Manhattan distance,
// so the triangle inequality holds. Two cities may share a point: weight 0.
CompleteMatrixGraph randomGridInstance(int n, std::mt19937& generator) {
    std::vector<int> x(n);
    std::vector<int> y(n);
    for (int city = 0; city < n; city++) {
        x[city] = static_cast<int>(generator() % 20);
        y[city] = static_cast<int>(generator() % 20);
    }
    CompleteMatrixGraph graph(n);
    for (int u = 0; u < n; u++) {
        for (int v = u + 1; v < n; v++) {
            graph.addEdge(u, v, std::abs(x[u] - x[v]) + std::abs(y[u] - y[v]));
        }
    }
    return graph;
}

// The shortest tour length, by trying every order of cities 1 .. n-1.
long long bruteForceOptimum(const Graph& graph) {
    std::vector<int> order;
    for (int city = 0; city < graph.vertexCount(); city++) {
        order.push_back(city);
    }
    long long best = Tour(order).length(graph);
    while (std::next_permutation(order.begin() + 1, order.end())) {
        best = std::min(best, Tour(order).length(graph));
    }
    return best;
}

} // namespace

TEST(MethodsAgainstBruteForce, HeldKarpIsOptimalAndNoMethodBeatsIt) {
    std::mt19937 generator(7);
    for (int round = 0; round < 40; round++) {
        const int n = 2 + round % 7;  // 2 to 8 cities
        const CompleteMatrixGraph graph = randomGridInstance(n, generator);
        const long long optimum = bruteForceOptimum(graph);
        EXPECT_EQ(solveHeldKarp(graph).length(graph), optimum) << "round " << round;
        for (const std::string& name : solvingMethodNames()) {
            const Tour tour = solvingMethodNamed(name)(graph);
            EXPECT_TRUE(tour.visitsEveryCityOnce(n)) << name << ", round " << round;
            EXPECT_EQ(tour.order()[0], 0) << name << ", round " << round;
            EXPECT_GE(tour.length(graph), optimum) << name << ", round " << round;
        }
    }
}
