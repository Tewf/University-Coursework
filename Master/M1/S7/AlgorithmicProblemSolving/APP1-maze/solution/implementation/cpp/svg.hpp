#ifndef SVG_HPP
#define SVG_HPP

#include <optional>
#include <span>
#include <string>

#include "cell.hpp"
#include "maze.hpp"

// Everything the drawing lets a caller choose, so that no size or colour is
// written into the drawing code. The defaults are the C version's.
struct SvgStyle {
    int cell_size = 20;  // side of one cell, in SVG units
    int margin = 10;     // blank border around the maze
    int wall_width = 2;
    int route_width = 3;
    std::string wall_colour = "#222222";
    std::string route_colour = "#1565C0";
    std::string exit_colour = "#E65100";
};

// Writes the maze to filename as SVG: one line per wall, plus the outer
// boundary, which is drawn closed because the exit is a cell and not a gap.
//
// route is drawn through the centres of its cells; exit_cell, when present,
// is filled. Returns false if the file cannot be written. The output is
// byte-identical to the C and Python versions for the same arguments.
bool write_maze_svg(const Maze &maze, const std::string &filename,
                    std::span<const Cell> route = {},
                    std::optional<Cell> exit_cell = std::nullopt,
                    const SvgStyle &style = SvgStyle{});

#endif  // SVG_HPP
