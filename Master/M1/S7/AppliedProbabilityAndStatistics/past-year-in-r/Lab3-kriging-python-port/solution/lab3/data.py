"""Loading the lab's three R workspaces into numpy arrays with named fields."""
import numpy as np
import pyreadr


def _read_single_table(path, renames=None):
    """Return the one table stored in the R workspace at `path` as a structured array.

    `renames` maps column names of the workspace to the field names wanted.
    Every column becomes a float64 field, so NaN separators survive.
    """
    workspace = pyreadr.read_r(str(path))
    (table,) = workspace.values()
    table = table.rename(columns=renames or {})
    array = np.zeros(len(table), dtype=[(name, "f8") for name in table.columns])
    for name in table.columns:
        array[name] = table[name].to_numpy(dtype=float)
    return array


def load_stations(path):
    """Return the weather stations as an array with fields `lon`, `lat` (degrees) and `temperature` (deg C)."""
    return _read_single_table(path, renames={"data": "temperature"})


def load_grid(path):
    """Return the forecast grid as an array with fields `lon` and `lat` (degrees)."""
    return _read_single_table(path)


def load_frontier(path):
    """Return the frontier polylines as an array with fields `lon` and `lat`.

    Separate polylines are divided by a row of NaN, so a line plot lifts the pen there.
    """
    return _read_single_table(path, renames={"x": "lon", "y": "lat"})
