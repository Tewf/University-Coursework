// The four-city instance of the subject's figure 2; the tour A B C D has length 18.
// AI-assisted with Claude Code (Anthropic) on 2026-10-05 and 2026-10-06. DALIA D2, see the report.

#include <gtest/gtest.h>

#include "DataStructures/Graph/CompleteMatrixGraph.h"
#include "DataStructures/Tour.h"

#include <sstream>

namespace {

// The four-city instance of the subject's figure 2; the tour A B C D has length 18.
CompleteMatrixGraph figureTwo() {
    CompleteMatrixGraph graph(4);
    graph.addEdge(0, 1, 5);
    graph.addEdge(0, 2, 8);
    graph.addEdge(0, 3, 6);
    graph.addEdge(1, 2, 4);
    graph.addEdge(1, 3, 7);
    graph.addEdge(2, 3, 3);
    return graph;
}

} // namespace

TEST(Tour, LengthClosesTheTour) {
    EXPECT_EQ(Tour({0, 1, 2, 3}).length(figureTwo()), 18);
    EXPECT_EQ(Tour({0, 2, 1, 3}).length(figureTwo()), 8 + 4 + 7 + 6);
}

TEST(Tour, TrivialToursHaveLengthZero) {
    EXPECT_EQ(Tour().length(figureTwo()), 0);
    EXPECT_EQ(Tour({2}).length(figureTwo()), 0);
}

TEST(Tour, ValidityNeedsEachCityExactlyOnce) {
    EXPECT_TRUE(Tour({3, 1, 0, 2}).visitsEveryCityOnce(4));
    EXPECT_FALSE(Tour({0, 1, 2}).visitsEveryCityOnce(4));
    EXPECT_FALSE(Tour({0, 1, 1, 2}).visitsEveryCityOnce(4));
    EXPECT_FALSE(Tour({0, 1, 2, 4}).visitsEveryCityOnce(4));
}

TEST(Tour, AppendsAndPrintsFromOne) {
    Tour tour;
    tour.append(2);
    tour.append(0);
    EXPECT_EQ(tour.order(), (std::vector<int>{2, 0}));
    std::ostringstream out;
    out << tour;
    EXPECT_EQ(out.str(), "3 1");
}
