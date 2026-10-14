// The contract and the pseudocode are in include/DataStructures/Tour.h.
//
// Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
// 2026-10-05.

#include "DataStructures/Tour.h"

Tour::Tour(std::vector<int> order) : cities(std::move(order)) {
}

const std::vector<int>& Tour::order() const {
    return cities;
}

void Tour::append(int city) {
    cities.push_back(city);
}

bool Tour::visitsEveryCityOnce(int cityCount) const {
    if (static_cast<int>(cities.size()) != cityCount) {
        return false;
    }
    std::vector<bool> seen(static_cast<std::size_t>(cityCount), false);
    for (int city : cities) {
        if (city < 0 || city >= cityCount || seen[static_cast<std::size_t>(city)]) {
            return false;
        }
        seen[static_cast<std::size_t>(city)] = true;
    }
    return true;
}

long long Tour::length(const Graph& graph) const {
    if (cities.size() < 2) {
        return 0;
    }
    long long total = 0;
    for (std::size_t i = 0; i + 1 < cities.size(); i++) {
        total += graph.weight(cities[i], cities[i + 1]);
    }
    total += graph.weight(cities.back(), cities.front());
    return total;
}

std::ostream& operator<<(std::ostream& out, const Tour& tour) {
    for (std::size_t i = 0; i < tour.cities.size(); i++) {
        out << (i == 0 ? "" : " ") << tour.cities[i] + 1;
    }
    return out;
}
