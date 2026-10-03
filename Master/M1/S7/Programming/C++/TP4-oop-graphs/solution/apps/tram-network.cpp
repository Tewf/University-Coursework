// Question 8: a small tram network as an AdjacenceMatrixWeightedGraph. The
// weight of an edge is the average travel time in minutes between two stops.
// The stops are Grenoble names, but the links and times are made up for the
// example: this is not the TAG timetable.
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

#include "adjacence_matrix_weighted_graph.hpp"

int main() {
    std::vector<std::string> stops = {"Gares", "Alsace-Lorraine", "Victor Hugo", "Chavant",
                                      "Grand'Place"};
    // Each tram runs both ways, so the matrix is symmetric.
    std::vector<std::vector<double>> minutes = {{0, 3, 0, 0, 0},
                                                {3, 0, 2, 0, 0},
                                                {0, 2, 0, 4, 0},
                                                {0, 0, 4, 0, 9},
                                                {0, 0, 0, 9, 0}};
    AdjacenceMatrixWeightedGraph tram(minutes);

    std::cout << tram.size() << " stops, " << tram.nb_edges()
              << " directed links (each two-way connection counts twice)\n";

    for (size_t from = 0; from < tram.size(); from++) {
        for (size_t to : tram.get_neighbors(from)) {
            if (from < to) {
                std::cout << "  " << stops[from] << " <-> " << stops[to] << ": "
                          << tram.get_weight(from, to) << " min\n";
            }
        }
    }

    tram.set_weight(3, 4, 7.5);  // a faster tram on that section, one way only
    std::cout << "after set_weight(3, 4, 7.5): Chavant -> Grand'Place " << tram.get_weight(3, 4)
              << " min, back " << tram.get_weight(4, 3) << " min\n";

    try {
        tram.get_weight(0, 4);
    } catch (const std::invalid_argument& error) {
        std::cout << "get_weight(0, 4) refused: " << error.what() << "\n";
    }
    return 0;
}
