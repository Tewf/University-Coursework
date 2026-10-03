// Question 3: a small social network as an AdjacenceMatrixGraph. An edge
// i -> j means "user i follows user j"; the users and links are made up.
#include <iostream>
#include <string>
#include <vector>

#include "adjacence_matrix_graph.hpp"

int main() {
    std::vector<std::string> users = {"Alice", "Bob", "Chloe", "Driss", "Emma"};
    //                                               Alice  Bob    Chloe  Driss  Emma
    std::vector<std::vector<bool>> follows = {/* Alice */ {false, true, true, false, false},
                                              /* Bob   */ {true, false, false, false, false},
                                              /* Chloe */ {false, true, false, false, false},
                                              /* Driss */ {true, true, true, false, false},
                                              /* Emma  */ {false, false, false, false, false}};
    AdjacenceMatrixGraph network(follows);

    std::cout << network.size() << " users, " << network.nb_edges() << " follow links\n";

    for (size_t user = 0; user < network.size(); user++) {
        std::cout << users[user] << " follows:";
        for (size_t followed : network.get_neighbors(user)) {
            std::cout << " " << users[followed];
        }

        // The followers are the column, not the row: every i with an edge i -> user.
        std::cout << "  | followed by:";
        for (size_t other = 0; other < network.size(); other++) {
            if (network.edge_exists(other, user)) {
                std::cout << " " << users[other];
            }
        }
        std::cout << "\n";
    }

    // std::boolalpha prints a bool as true / false instead of 1 / 0.
    std::cout << std::boolalpha;
    std::cout << "Bob follows Alice back: " << network.edge_exists(1, 0) << "\n";
    std::cout << "Bob follows Chloe back: " << network.edge_exists(1, 2) << "\n";
    return 0;
}
