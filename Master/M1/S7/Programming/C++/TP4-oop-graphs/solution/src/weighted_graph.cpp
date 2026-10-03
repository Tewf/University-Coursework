#include "weighted_graph.hpp"

double WeightedGraph::path_weight(const std::vector<size_t>& path) const {
    double total = 0;
    for (size_t k = 0; k + 1 < path.size(); k++) {
        total = total + get_weight(path[k], path[k + 1]);
    }
    return total;
}
