#include "generator.hpp"

namespace {

// xorshift64*, so that a run depends on its seed and on nothing else: a
// library generator would tie the measurements to whichever standard library
// happened to build them. Same constants as the C and Python versions, so one
// seed gives one maze in all three.
class Random {
public:
    explicit Random(std::uint64_t seed)
        // A zero seed would leave xorshift stuck at zero for ever.
        : state_(seed * 6364136223846793005ULL + 1442695040888963407ULL) {}

    std::uint64_t next() {
        std::uint64_t x = state_;
        x ^= x >> 12;
        x ^= x << 25;
        x ^= x >> 27;
        state_ = x;
        return x * 2685821657736338717ULL;
    }

    // Uniform in the inclusive range [low, high]. Requires low <= high, which
    // the caller guarantees by never cutting an axis of extent 0.
    int in(int low, int high) {
        const std::uint64_t span = static_cast<std::uint64_t>(high - low) + 1;
        return low + static_cast<int>(next() % span);
    }

private:
    std::uint64_t state_;
};

// Opens the doors of a region one cell thick, joining its cells end to end.
// One of the two loops is empty by construction, and on a single cell both
// are, so the same code covers a row, a column and one cell.
void span_corridor(Maze &maze, Cell p, Cell q) {
    for (int x = p.x; x < q.x; ++x) {
        maze.open_door({x, p.y}, {x + 1, p.y});
    }
    for (int y = p.y; y < q.y; ++y) {
        maze.open_door({p.x, y}, {p.x, y + 1});
    }
}

std::unique_ptr<RegionNode> divide(Maze &maze, Random &rng, Cell p, Cell q,
                                   RegionNode *parent) {
    auto node = std::make_unique<RegionNode>(p, q, parent);

    if (p.x == q.x || p.y == q.y) {  // a corridor: nothing left to decide
        span_corridor(maze, p, q);
        return node;
    }

    // Both sides are at least two cells, so both axes admit a wall and the
    // coin needs no feasibility test in front of it. The three draws stay in
    // this order: it is what makes a seed portable across the versions.
    const int axis = rng.in(0, 1);
    const int other = 1 - axis;
    node->axis = axis;
    node->wall = rng.in(p.on(axis), q.on(axis) - 1);
    node->door = rng.in(p.on(other), q.on(other));

    const auto [left_side, right_side] = node->door_cells();
    maze.open_door(left_side, right_side);

    node->left = divide(maze, rng, p, q.with(axis, node->wall), node.get());
    node->right = divide(maze, rng, p.with(axis, node->wall + 1), q, node.get());
    return node;
}

}  // namespace

Labyrinth generate_labyrinth(int width, int height, std::uint64_t seed) {
    Labyrinth labyrinth{Maze(width, height), nullptr};
    Random rng(seed);
    labyrinth.tree = divide(labyrinth.graph, rng, {0, 0},
                            {width - 1, height - 1}, nullptr);
    return labyrinth;
}
