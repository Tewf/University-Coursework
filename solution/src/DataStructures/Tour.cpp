// The contract is in include/DataStructures/Tour.h.
//
// AI use: written with Claude Fable 5.1 (Anthropic) on 2026-10-05.

#include "DataStructures/Tour.h"

#include <vector>

bool visitsEveryCityOnce(const Tour& tour, int cityCount) {
    if (static_cast<int>(tour.order.size()) != cityCount) {
        return false;
    }
    std::vector<bool> seen(static_cast<std::size_t>(cityCount), false);
    for (int city : tour.order) {
        if (city < 0 || city >= cityCount || seen[static_cast<std::size_t>(city)]) {
            return false;
        }
        seen[static_cast<std::size_t>(city)] = true;
    }
    return true;
}

long long tourLength(const Tour& tour, const DistanceMatrix& distances) {
    if (tour.order.size() < 2) {
        return 0;
    }
    long long length = 0;
    for (std::size_t step = 0; step + 1 < tour.order.size(); step++) {
        length += distances.distance(tour.order[step], tour.order[step + 1]);
    }
    length += distances.distance(tour.order.back(), tour.order.front());
    return length;
}
