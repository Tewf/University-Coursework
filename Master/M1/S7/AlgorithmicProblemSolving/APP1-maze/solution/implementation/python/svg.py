"""Drawing a maze, and a route through it, as SVG."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from cell import Cell
from maze import Maze


@dataclass(frozen=True)
class SvgStyle:
    """Everything the drawing lets a caller choose, so that no size or colour
    is written into the drawing code. The defaults are the C version's."""
    cell_size: int = 20  # side of one cell, in SVG units
    margin: int = 10     # blank border around the maze
    wall_width: int = 2
    route_width: int = 3
    wall_colour: str = "#222222"
    route_colour: str = "#1565C0"
    exit_colour: str = "#E65100"


def write_maze_svg(maze: Maze, filename: str, route: Sequence[Cell] = (),
                   exit_cell: Cell | None = None,
                   style: SvgStyle = SvgStyle()) -> bool:
    """Writes the maze to filename as SVG: one line per wall, plus the outer
    boundary, drawn closed because the exit is a cell and not a gap. route is
    drawn through the centres of its cells; exit_cell, when given, is filled.
    Returns False if the file cannot be written. The output is byte-identical
    to the C and C++ versions for the same arguments."""
    def at(grid: int) -> int:
        return style.margin + grid * style.cell_size

    def centre(grid: int) -> int:
        return at(grid) + style.cell_size // 2

    def line(x1: int, y1: int, x2: int, y2: int, colour: str, width: int) -> str:
        return (f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}"'
                f' stroke-width="{width}" stroke-linecap="square"/>\n')

    def wall(x1: int, y1: int, x2: int, y2: int) -> str:
        return line(x1, y1, x2, y2, style.wall_colour, style.wall_width)

    w, h = maze.width, maze.height
    width = 2 * style.margin + w * style.cell_size
    height = 2 * style.margin + h * style.cell_size
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}"'
             f' height="{height}" viewBox="0 0 {width} {height}">\n',
             '  <rect width="100%" height="100%" fill="white"/>\n']
    if exit_cell is not None:
        parts.append(f'  <rect x="{at(exit_cell.x)}" y="{at(exit_cell.y)}"'
                     f' width="{style.cell_size}" height="{style.cell_size}"'
                     f' fill="{style.exit_colour}" fill-opacity="0.25"/>\n')

    # The area is enclosed on every side: the exit is a cell, not a gap.
    parts += [wall(at(0), at(0), at(w), at(0)), wall(at(0), at(h), at(w), at(h)),
              wall(at(0), at(0), at(0), at(h)), wall(at(w), at(0), at(w), at(h))]

    # One segment wherever two neighbouring cells have no door between them.
    for y in range(h):
        for x in range(w):
            if x + 1 < w and not maze.has_door(Cell(x, y), Cell(x + 1, y)):
                parts.append(wall(at(x + 1), at(y), at(x + 1), at(y + 1)))
            if y + 1 < h and not maze.has_door(Cell(x, y), Cell(x, y + 1)):
                parts.append(wall(at(x), at(y + 1), at(x + 1), at(y + 1)))

    for before, after in zip(route, route[1:]):
        parts.append(line(centre(before.x), centre(before.y), centre(after.x),
                          centre(after.y), style.route_colour, style.route_width))
    parts.append("</svg>\n")
    try:
        with open(filename, "w", encoding="ascii", newline="\n") as out:
            out.write("".join(parts))
    except OSError:
        return False
    return True
