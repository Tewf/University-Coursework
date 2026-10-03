// Questions 12 and 13: a small map as a CoordinatesGraph, measured with the
// Euclidean distance and then with the Manhattan distance. The coordinates are in
// kilometres on a made-up grid, roughly placed: illustrative, not surveyed.
#include <iostream>
#include <string>
#include <vector>

#include "coordinates_graph.hpp"

int main() {
    std::vector<std::string> places = {"Bastille", "Gare", "Campus", "Musée", "Stade"};
    std::vector<Point> points = {{0.0, 0.0}, {-1.5, -0.5}, {3.0, -1.5}, {0.5, 0.5}, {1.5, -1.0}};
    CoordinatesGraph map(points);

    std::cout << map.size() << " places, " << map.nb_edges() << " directed edges\n";
    for (size_t i = 0; i < map.size(); i++) {
        for (size_t j = i + 1; j < map.size(); j++) {
            std::cout << "  " << places[i] << " - " << places[j] << ": " << map.get_weight(i, j)
                      << " km\n";
        }
    }

    std::vector<size_t> route = {1, 0, 3, 4, 2};  // Gare, Bastille, Musée, Stade, Campus
    std::cout << "route Gare > Bastille > Musée > Stade > Campus: " << map.path_weight(route)
              << " km\n";
    std::cout << "straight Gare - Campus: " << map.get_weight(1, 2) << " km\n";

    // The same places, with the metric passed as a function pointer.
    CoordinatesGraph streets(points, manhattan_distance);
    std::cout << "Manhattan Gare - Campus: " << streets.get_weight(1, 2) << " km\n";
    std::cout << "Manhattan Bastille - Musée: " << streets.get_weight(0, 3) << " km\n";
    return 0;
}
