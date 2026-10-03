// Question 16: one find_path, written once in Graph, run on the three kinds
// of graph of the TP. The data are the small made-up examples of the other
// programs in apps/.
#include <iostream>
#include <string>
#include <vector>

#include "adjacence_matrix_graph.hpp"
#include "adjacence_matrix_weighted_graph.hpp"
#include "coordinates_graph.hpp"

// Prints the path from `start` to `end` found in `graph`, using `names` for
// the vertices, and returns it. Takes any Graph: the call to find_path does
// not know which kind of graph it searches.
std::vector<size_t> print_path(const Graph& graph, const std::vector<std::string>& names,
                               size_t start, size_t end) {
    std::vector<size_t> path = graph.find_path(start, end);
    std::cout << "  " << names[start] << " to " << names[end] << ":";
    if (path.empty()) {
        std::cout << " no path";
    }
    for (size_t k = 0; k < path.size(); k++) {
        if (k > 0) {
            std::cout << " >";
        }
        std::cout << " " << names[path[k]];
    }
    std::cout << "\n";
    return path;
}

// The same, then the total weight of the path when there is one.
void print_weighted_path(const WeightedGraph& graph, const std::vector<std::string>& names,
                         size_t start, size_t end, const std::string& unit) {
    std::vector<size_t> path = print_path(graph, names, start, end);
    if (!path.empty()) {
        std::cout << "    total: " << graph.path_weight(path) << " " << unit << "\n";
    }
}

int main() {
    std::vector<std::string> users = {"Alice", "Bob", "Chloe", "Driss", "Emma"};
    AdjacenceMatrixGraph network({{false, true, true, false, false},
                                  {true, false, false, false, false},
                                  {false, true, false, false, false},
                                  {true, true, true, false, false},
                                  {false, false, false, false, false}});
    std::cout << "Social network (i -> j: i follows j)\n";
    print_path(network, users, 3, 2);
    print_path(network, users, 2, 3);
    print_path(network, users, 4, 0);

    std::vector<std::string> stops = {"Gares", "Alsace-Lorraine", "Victor Hugo", "Chavant",
                                      "Grand'Place"};
    AdjacenceMatrixWeightedGraph tram({{0, 3, 0, 0, 0},
                                       {3, 0, 2, 0, 0},
                                       {0, 2, 0, 4, 0},
                                       {0, 0, 4, 0, 9},
                                       {0, 0, 0, 9, 0}});
    std::cout << "Tram network (minutes)\n";
    print_weighted_path(tram, stops, 0, 4, "min");
    print_weighted_path(tram, stops, 3, 0, "min");

    std::vector<std::string> places = {"Bastille", "Gare", "Campus", "Musée", "Stade"};
    CoordinatesGraph map({{0.0, 0.0}, {-1.5, -0.5}, {3.0, -1.5}, {0.5, 0.5}, {1.5, -1.0}});
    std::cout << "Map (km, Euclidean)\n";
    print_weighted_path(map, places, 1, 2, "km");
    print_weighted_path(map, places, 2, 2, "km");
    return 0;
}
