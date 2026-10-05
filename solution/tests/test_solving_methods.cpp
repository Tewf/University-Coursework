#include <gtest/gtest.h>

#include "SolvingMethods.h"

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
    const DistanceMatrix distances(5);
    const Tour tour = solveTrivial(distances);
    EXPECT_EQ(tour.order, (std::vector<int>{0, 1, 2, 3, 4}));
    EXPECT_TRUE(visitsEveryCityOnce(tour, 5));
}

TEST(Trivial, HandlesAnEmptyInstance) {
    EXPECT_TRUE(solveTrivial(DistanceMatrix(0)).order.empty());
}

TEST(UnimplementedMethods, SayTheyAreNotImplemented) {
    const DistanceMatrix distances(3);
    EXPECT_THROW(solveHeldKarp(distances), std::logic_error);
    EXPECT_THROW(solveNearestNeighbour(distances), std::logic_error);
    EXPECT_THROW(solveTwoOpt(distances), std::logic_error);
}
