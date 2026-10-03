#include "complete_graph.hpp"

size_t CompleteGraph::nb_edges() const {
    if (size() == 0) {
        return 0;  // size() - 1 would wrap around to a huge number
    }
    return size() * (size() - 1);
}

bool CompleteGraph::edge_exists(size_t i, size_t j) const {
    check_vertex(i, "CompleteGraph::edge_exists");
    check_vertex(j, "CompleteGraph::edge_exists");
    return i != j;
}

std::vector<size_t> CompleteGraph::get_neighbors(size_t i) const {
    check_vertex(i, "CompleteGraph::get_neighbors");
    std::vector<size_t> neighbors;
    for (size_t j = 0; j < size(); j++) {
        if (j != i) {
            neighbors.push_back(j);
        }
    }
    return neighbors;
}
