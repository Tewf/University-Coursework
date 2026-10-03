#pragma once

#include <cstddef>
#include <vector>

// What every graph of the library offers, whatever its storage: a directed
// graph on the vertices 0 .. size() - 1.
//
// Graph is abstract (its methods are pure virtual, "= 0"): it cannot be
// created by itself, only through a class that implements every method.
class Graph {
public:
    // Virtual so that destroying a derived graph through a Graph pointer runs
    // the derived class's destructor too.
    virtual ~Graph() = default;

    // The number of vertices.
    virtual size_t size() const = 0;

    // The number of edges. An edge i -> j and an edge j -> i count as two.
    virtual size_t nb_edges() const = 0;

    // True if there is an edge from i to j.
    // Throws std::invalid_argument if i or j is not a vertex.
    virtual bool edge_exists(size_t i, size_t j) const = 0;

    // The vertices j with an edge i -> j, in increasing order.
    // Throws std::invalid_argument if i is not a vertex.
    virtual std::vector<size_t> get_neighbors(size_t i) const = 0;

    // A path from `start` to `end` found by depth-first search: the vertices
    // from start to end, each one with an edge to the next. Empty when no path
    // exists; {start} when start == end. Not necessarily the shortest path.
    // Written once here with get_neighbors, so every derived graph has it.
    // Throws std::invalid_argument if start or end is not a vertex.
    std::vector<size_t> find_path(size_t start, size_t end) const;

protected:
    // Throws std::invalid_argument, naming `where`, if `vertex` >= size().
    // Shared by the derived classes so every method refuses bad vertices alike.
    void check_vertex(size_t vertex, const char* where) const;

private:
    // The recursive part of find_path: tries to reach `end` from `current`,
    // never entering a vertex already marked in `visited`. On success returns
    // true with `path` ending at `end`; on failure `path` is as it was.
    bool depth_first_search(size_t current, size_t end, std::vector<bool>& visited,
                            std::vector<size_t>& path) const;
};
