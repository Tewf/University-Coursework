#include "graph.hpp"

#include <stdexcept>
#include <string>

void Graph::check_vertex(size_t vertex, const char* where) const {
    if (vertex >= size()) {
        throw std::invalid_argument(std::string(where) + ": " + std::to_string(vertex) +
                                    " is not a vertex");
    }
}

std::vector<size_t> Graph::find_path(size_t start, size_t end) const {
    check_vertex(start, "Graph::find_path");
    check_vertex(end, "Graph::find_path");

    std::vector<bool> visited(size(), false);
    std::vector<size_t> path;
    depth_first_search(start, end, visited, path);
    return path;  // still empty if the search failed
}

bool Graph::depth_first_search(size_t current, size_t end, std::vector<bool>& visited,
                               std::vector<size_t>& path) const {
    visited[current] = true;
    path.push_back(current);
    if (current == end) {
        return true;
    }

    // get_neighbors is virtual: this call runs the derived class's version,
    // whatever the storage of the graph.
    for (size_t next : get_neighbors(current)) {
        if (!visited[next]) {
            if (depth_first_search(next, end, visited, path)) {
                return true;
            }
        }
    }

    // A dead end: take `current` back off the path. It stays visited, since
    // every way out of it has already been tried.
    path.pop_back();
    return false;
}
