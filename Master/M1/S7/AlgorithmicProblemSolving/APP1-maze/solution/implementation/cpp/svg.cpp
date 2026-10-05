#include "svg.hpp"

#include <fstream>

namespace {

int at(const SvgStyle &style, int grid) {
    return style.margin + grid * style.cell_size;
}

int centre(const SvgStyle &style, int grid) {
    return at(style, grid) + style.cell_size / 2;
}

void line(std::ostream &out, int x1, int y1, int x2, int y2,
          const std::string &colour, int width) {
    out << "  <line x1=\"" << x1 << "\" y1=\"" << y1 << "\" x2=\"" << x2
        << "\" y2=\"" << y2 << "\" stroke=\"" << colour << "\" stroke-width=\""
        << width << "\" stroke-linecap=\"square\"/>\n";
}

}  // namespace

bool write_maze_svg(const Maze &maze, const std::string &filename,
                    std::span<const Cell> route, std::optional<Cell> exit_cell,
                    const SvgStyle &style) {
    std::ofstream out(filename);
    if (!out) {
        return false;
    }
    const int w = maze.width();
    const int h = maze.height();
    const int width = 2 * style.margin + w * style.cell_size;
    const int height = 2 * style.margin + h * style.cell_size;
    const auto wall = [&](int x1, int y1, int x2, int y2) {
        line(out, x1, y1, x2, y2, style.wall_colour, style.wall_width);
    };

    out << "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"" << width
        << "\" height=\"" << height << "\" viewBox=\"0 0 " << width << ' '
        << height << "\">\n";
    out << "  <rect width=\"100%\" height=\"100%\" fill=\"white\"/>\n";

    if (exit_cell) {
        out << "  <rect x=\"" << at(style, exit_cell->x) << "\" y=\""
            << at(style, exit_cell->y) << "\" width=\"" << style.cell_size
            << "\" height=\"" << style.cell_size << "\" fill=\""
            << style.exit_colour << "\" fill-opacity=\"0.25\"/>\n";
    }

    // The area is enclosed on every side: the exit is a cell, not a gap.
    wall(at(style, 0), at(style, 0), at(style, w), at(style, 0));
    wall(at(style, 0), at(style, h), at(style, w), at(style, h));
    wall(at(style, 0), at(style, 0), at(style, 0), at(style, h));
    wall(at(style, w), at(style, 0), at(style, w), at(style, h));

    // One segment wherever two neighbouring cells have no door between them.
    for (int y = 0; y < h; ++y) {
        for (int x = 0; x < w; ++x) {
            if (x + 1 < w && !maze.has_door({x, y}, {x + 1, y})) {
                wall(at(style, x + 1), at(style, y), at(style, x + 1),
                     at(style, y + 1));
            }
            if (y + 1 < h && !maze.has_door({x, y}, {x, y + 1})) {
                wall(at(style, x), at(style, y + 1), at(style, x + 1),
                     at(style, y + 1));
            }
        }
    }

    for (std::size_t i = 1; i < route.size(); ++i) {
        line(out, centre(style, route[i - 1].x), centre(style, route[i - 1].y),
             centre(style, route[i].x), centre(style, route[i].y),
             style.route_colour, style.route_width);
    }

    out << "</svg>\n";
    out.close();
    return !out.fail();
}
