"""Drawing temperature fields over France: frontier, stations and colour scale."""
import numpy as np


def draw_frontier(ax, frontier, grid):
    """Draw `frontier` on `ax`, framed on the extent of `grid`, with longitude and latitude on true proportions."""
    ax.plot(frontier["lon"], frontier["lat"], color="0.25", linewidth=0.6)
    ax.set_xlim(grid["lon"].min(), grid["lon"].max())
    ax.set_ylim(grid["lat"].min(), grid["lat"].max())
    ax.set_aspect(1 / np.cos(np.radians(grid["lat"].mean())))
    ax.set_xlabel("longitude (degrees east)")
    ax.set_ylabel("latitude (degrees north)")


def draw_field(fig, ax, grid, values, frontier, colour_label, stations=None, cmap="Blues"):
    """Fill `ax` with `values` known on `grid`, add a colour bar, the frontier and optionally the stations."""
    filled = ax.tricontourf(grid["lon"], grid["lat"], values, levels=16, cmap=cmap)
    fig.colorbar(filled, ax=ax, label=colour_label, shrink=0.8)
    draw_frontier(ax, frontier, grid)
    if stations is not None:
        ax.scatter(stations["lon"], stations["lat"], s=6, color="black", label="stations")
        ax.legend(loc="lower left")


def draw_stations(fig, ax, stations, frontier, grid, cmap="Blues"):
    """Draw the stations on the map of France, coloured by temperature, with a colour bar."""
    points = ax.scatter(stations["lon"], stations["lat"], c=stations["temperature"], s=22, cmap=cmap,
                        edgecolors="0.3", linewidths=0.4)
    fig.colorbar(points, ax=ax, label="mean temperature (deg C)", shrink=0.8)
    draw_frontier(ax, frontier, grid)
