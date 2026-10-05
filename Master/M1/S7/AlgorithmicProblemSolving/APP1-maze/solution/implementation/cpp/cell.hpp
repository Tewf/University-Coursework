#ifndef CELL_HPP
#define CELL_HPP

// A cell of the grid, addressed by column x and row y, both counted from 0 at
// the upper-left corner.
//
// Coordinates are reachable by index as well as by name, so that code working
// on "the axis being cut" needs no separate case per axis: axis 0 is x, axis 1
// is y, and 1 - axis is the other one.
struct Cell {
    int x = 0;
    int y = 0;

    // Coordinate on the given axis. Requires axis to be 0 or 1.
    constexpr int on(int axis) const { return axis == 0 ? x : y; }

    // A copy with its axis coordinate replaced. Requires axis to be 0 or 1.
    constexpr Cell with(int axis, int value) const {
        return axis == 0 ? Cell{value, y} : Cell{x, value};
    }

    // The cell whose axis coordinate is along and whose other one is across.
    // Requires axis to be 0 or 1.
    static constexpr Cell at(int axis, int along, int across) {
        return axis == 0 ? Cell{along, across} : Cell{across, along};
    }

    // True when the two cells share a side, which is the only way a door can
    // join them.
    constexpr bool adjacent(Cell other) const {
        const int dx = x > other.x ? x - other.x : other.x - x;
        const int dy = y > other.y ? y - other.y : other.y - y;
        return dx + dy == 1;
    }

    friend constexpr bool operator==(Cell, Cell) = default;
};

#endif  // CELL_HPP
