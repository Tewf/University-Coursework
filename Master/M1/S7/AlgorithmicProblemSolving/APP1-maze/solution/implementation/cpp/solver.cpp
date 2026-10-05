#include "solver.hpp"

#include <algorithm>
#include <cmath>

std::string_view heuristic_name(Heuristic heuristic) {
    switch (heuristic) {
        case Heuristic::None:      return "none";
        case Heuristic::Manhattan: return "manhattan";
        case Heuristic::Euclidean: return "euclidean";
    }
    return "unknown";
}

std::string_view guide_name(HeuristicUse use) {
    switch (use) {
        case HeuristicUse::TieBreak: return "tie-break";
        case HeuristicUse::Priority: return "priority";
    }
    return "unknown";
}

namespace {

// ------------------------------------------------------ a binary min-heap ---

struct HeapItem {
    double priority;
    double estimate;
    long distance;
    Cell cell;
};

bool item_before(const HeapItem &a, const HeapItem &b) {
    if (a.priority != b.priority) {
        return a.priority < b.priority;
    }
    return a.estimate < b.estimate;
}

// The C version's heap, sift for sift, rather than std::priority_queue: items
// equal on (priority, estimate) leave in an order that depends on the sift
// rule, and the cells-examined counts depend on that order. Keeping the rule
// keeps the three versions' counts identical.
class Heap {
public:
    bool empty() const { return items_.empty(); }

    void push(const HeapItem &item) {
        std::size_t i = items_.size();
        items_.push_back(item);
        while (i > 0) {
            const std::size_t parent = (i - 1) / 2;
            if (!item_before(item, items_[parent])) {
                break;
            }
            items_[i] = items_[parent];
            i = parent;
        }
        items_[i] = item;
    }

    HeapItem pop() {
        const HeapItem best = items_.front();
        const HeapItem last = items_.back();
        items_.pop_back();
        const std::size_t count = items_.size();
        std::size_t i = 0;
        while (true) {
            const std::size_t left = 2 * i + 1;
            std::size_t smallest = i;
            if (left < count && item_before(items_[left], last)) {
                smallest = left;
            }
            if (left + 1 < count &&
                item_before(items_[left + 1],
                            smallest == i ? last : items_[left])) {
                smallest = left + 1;
            }
            if (smallest == i) {
                break;
            }
            items_[i] = items_[smallest];
            i = smallest;
        }
        if (count > 0) {
            items_[i] = last;
        }
        return best;
    }

private:
    std::vector<HeapItem> items_;
};

// ------------------------------------------------------- the graph search ---

double estimate_to(Cell c, Cell exit, Heuristic heuristic) {
    const double dx = static_cast<double>(c.x - exit.x);
    const double dy = static_cast<double>(c.y - exit.y);
    switch (heuristic) {
        case Heuristic::Manhattan: return std::fabs(dx) + std::fabs(dy);
        case Heuristic::Euclidean: return std::sqrt(dx * dx + dy * dy);
        case Heuristic::None:      break;
    }
    return 0.0;
}

}  // namespace

Route solve_on_graph(const Maze &maze, Cell start, Cell exit,
                     Heuristic heuristic, HeuristicUse use) {
    Route route;
    if (!maze.contains(start) || !maze.contains(exit)) {
        return route;
    }
    const bool priority = use == HeuristicUse::Priority;
    std::vector<long> distance(maze.cell_count(), -1);  // -1: not reached
    std::vector<Cell> parent(maze.cell_count());
    std::vector<bool> settled(maze.cell_count(), false);
    Heap heap;

    const double h = estimate_to(start, exit, heuristic);
    distance[maze.index(start)] = 0;
    parent[maze.index(start)] = start;
    heap.push({priority ? h : 0.0, h, 0, start});

    while (!heap.empty()) {
        const HeapItem item = heap.pop();
        const std::size_t here = maze.index(item.cell);
        if (settled[here]) {
            continue;  // a stale copy left by an earlier relaxation
        }
        settled[here] = true;
        ++route.examined;
        if (item.cell == exit) {
            break;
        }
        for (const Cell next : maze.neighbours(item.cell)) {
            const std::size_t there = maze.index(next);
            const long through = item.distance + 1;  // one door, one step
            if (distance[there] >= 0 && distance[there] <= through) {
                continue;
            }
            distance[there] = through;
            parent[there] = item.cell;
            const double estimate = estimate_to(next, exit, heuristic);
            const double cost = static_cast<double>(through);
            heap.push({priority ? cost + estimate : cost, estimate, through, next});
        }
    }

    if (distance[maze.index(exit)] < 0) {
        return route;
    }
    for (Cell walk = exit;; walk = parent[maze.index(walk)]) {
        route.cells.push_back(walk);
        if (walk == start) {
            break;
        }
    }
    std::reverse(route.cells.begin(), route.cells.end());
    return route;
}

// -------------------------------------------------------- the tree search ---

namespace {

// Appends the cells from a to b, excluding a, along a corridor: the region is
// one cell thick, so they differ on at most one axis.
void append_corridor(std::vector<Cell> &out, Cell a, Cell b) {
    while (a != b) {
        if (a.x != b.x) {
            a.x += a.x < b.x ? 1 : -1;
        } else {
            a.y += a.y < b.y ? 1 : -1;
        }
        out.push_back(a);
    }
}

void route_in_region(const RegionNode &node, Cell a, Cell b, Route &route,
                     TreeBranching *branching) {
    ++route.examined;
    if (node.is_leaf()) {
        append_corridor(route.cells, a, b);
        return;
    }
    const auto [near_side, far_side] = node.door_cells();
    const RegionNode &left = *node.left;
    const RegionNode &right = *node.right;

    for (const RegionNode *side : {&left, &right}) {
        if (side->holds(a) && side->holds(b)) {
            if (branching != nullptr) { ++branching->one_way; }
            route_in_region(*side, a, b, route, branching);
            return;
        }
    }
    // Separated, so the door is on the route.
    if (branching != nullptr) { ++branching->two_way; }
    if (left.holds(a)) {
        route_in_region(left, a, near_side, route, branching);
        route.cells.push_back(far_side);
        route_in_region(right, far_side, b, route, branching);
    } else {
        route_in_region(right, a, far_side, route, branching);
        route.cells.push_back(near_side);
        route_in_region(left, near_side, b, route, branching);
    }
}

}  // namespace

Route solve_on_tree(const RegionNode &root, Cell start, Cell exit,
                    TreeBranching *branching) {
    Route route;
    if (!root.holds(start) || !root.holds(exit)) {
        return route;
    }
    route.cells.push_back(start);
    route_in_region(root, start, exit, route, branching);
    return route;
}
