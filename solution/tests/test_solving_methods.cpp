// The method table behind -m, and the trivial method.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-06. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "SolvingMethods.h"
#include "DataStructures/Graph/AdjacencyListGraph.h"
#include "DataStructures/Graph/CompleteMatrixGraph.h"

#include <stdexcept>

TEST(SolvingMethods, TheSubjectsTwoNamesExist) {
    EXPECT_EQ(solvingMethodNamed("trivial"), &solveTrivial);
    EXPECT_EQ(solvingMethodNamed("held-karp"), &solveHeldKarp);
    EXPECT_NO_THROW(solvingMethodNamed(defaultSolvingMethodName));
}

TEST(SolvingMethods, UnknownNamesAreRefusedWithTheList) {
    try {
        solvingMethodNamed("magic");
        FAIL() << "no exception";
    } catch (const std::invalid_argument& error) {
        EXPECT_NE(std::string(error.what()).find("trivial"), std::string::npos);
    }
}

TEST(SolvingMethods, EveryNamedMethodResolves) {
    for (const std::string& name : solvingMethodNames()) {
        EXPECT_NE(solvingMethodNamed(name), nullptr) << name;
    }
}

TEST(Trivial, VisitsCitiesInIndexOrder) {
    const CompleteMatrixGraph graph(5);
    const Tour tour = solveTrivial(graph);
    EXPECT_EQ(tour.order(), (std::vector<int>{0, 1, 2, 3, 4}));
    EXPECT_TRUE(tour.visitsEveryCityOnce(5));
}

TEST(Trivial, RefusesAnIncompleteGraph) {
    AdjacencyListGraph graph(3);
    graph.addEdge(0, 1, 2);
    EXPECT_THROW(solveTrivial(graph), std::invalid_argument);
}

TEST(Trivial, HandlesAnEmptyInstance) {
    EXPECT_TRUE(solveTrivial(CompleteMatrixGraph(0)).order().empty());
}

TEST(UnimplementedMethods, SayTheyAreNotImplemented) {
    const CompleteMatrixGraph graph(3);
    EXPECT_THROW(solveHeldKarp(graph), std::logic_error);
}
