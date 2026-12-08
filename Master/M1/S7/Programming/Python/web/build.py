"""Build the weather figure's data for the course page.

Run from the repository root:

    python3 Master/M1/S7/Programming/Python/web/build.py

Reads only this practical's own tracked files and writes web/weather.json
beside itself, so the page never shows a number that no file holds:

  - TP1-environments/solution/WeatherMapApp/main.py
        TOWNS (name, pixel, latitude, longitude), MAP_SIZE and the colour scale;
  - TP1-environments/solution/WeatherMapApp/test_main.py
        the geographic box the pixels describe (WEST, SOUTH, EAST, NORTH);
  - TP1-environments/solution/WeatherMapApp/environment_check.ipynb
        the saved output of one run of fetch_temperatures(), and when it ran.

The grid lines are derived from the box with the formula main.py documents,
which is the same one test_main.py recomputes every town's pixels with.

Python 3 standard library only; no state, no network: rerunning rebuilds the
same bytes.
"""
import ast
import json
import math
import re
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent          # .../Programming/Python
APP = UNIT / "TP1-environments" / "solution" / "WeatherMapApp"
MAIN = APP / "main.py"
TESTS = APP / "test_main.py"
NOTEBOOK = APP / "environment_check.ipynb"
OUT = Path(__file__).resolve().parent / "weather.json"

TEMPERATURE_LINE = re.compile(r"^(?P<name>\S.*?)\s+(?P<celsius>-?\d+(?:\.\d+)?)\s*°C\s*$")


def assignments(tree):
    """Yield {(target names): ast value node} for every plain assignment."""
    for node in ast.walk(tree):
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            targets = [node.target]
        for target in targets:
            if isinstance(target, ast.Name):
                yield target.id, node.value
            elif isinstance(target, ast.Tuple):
                yield [part.id for part in target.elts if isinstance(part, ast.Name)], node.value


def parse_towns(node):
    """Read the TOWNS table: name -> Town(x, y, latitude, longitude)."""
    towns = {}
    for key, value in zip(node.keys, node.values):
        if not (isinstance(key, ast.Constant) and isinstance(value, ast.Call)
                and isinstance(value.func, ast.Name) and value.func.id == "Town"
                and len(value.args) == 4):
            raise ValueError("TOWNS holds a row this reader cannot parse")
        try:
            # literal_eval rather than .value: a negative longitude is
            # UnaryOp(USub, Constant) in the tree, not a plain Constant.
            x, y, latitude, longitude = (ast.literal_eval(a) for a in value.args)
        except ValueError as exc:
            raise ValueError("TOWNS holds a row this reader cannot parse") from exc
        towns[key.value] = {"x": x, "y": y,
                            "latitude": latitude, "longitude": longitude}
    return towns


def parse_box(tree):
    """Read WEST, SOUTH, EAST, NORTH from the test that recomputes them."""
    for names, value in assignments(tree):
        if names == ["WEST", "SOUTH", "EAST", "NORTH"]:
            west, south, east, north = ast.literal_eval(value)
            return {"west": west, "south": south, "east": east, "north": north}
    raise ValueError("test_main.py no longer names the geographic box")


def parse_run(notebook):
    """Read the recorded temperatures and the moment the cell ran."""
    nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    for cell in nb["cells"]:
        source = "".join(cell["source"])
        if cell["cell_type"] == "code" and "fetch_temperatures()" in source:
            text = "".join("".join(o.get("text", [])) for o in cell["outputs"])
            readings = {}
            for line in text.splitlines():
                match = TEMPERATURE_LINE.match(line)
                if match:
                    readings[match["name"]] = float(match["celsius"])
            recorded = cell.get("metadata", {}).get("execution", {}).get("iopub.execute_input")
            return readings, recorded
    raise ValueError("the notebook no longer records a fetch_temperatures run")


def main():
    app_tree = ast.parse(MAIN.read_text(encoding="utf-8"))
    # Tuple targets ("A, B = 1, 2") yield list keys; only plain names name
    # the constants this builder reads.
    named = {name: value for name, value in assignments(app_tree)
             if isinstance(name, str)}
    towns = parse_towns(named["TOWNS"])
    width, height = ast.literal_eval(named["MAP_SIZE"])
    scale = [{"below": bound, "colour": colour}
             for bound, colour in ast.literal_eval(named["TEMPERATURE_COLOURS"])]
    hottest = ast.literal_eval(named["HOTTEST_COLOUR"])
    box = parse_box(ast.parse(TESTS.read_text(encoding="utf-8")))

    readings, recorded = parse_run(NOTEBOOK)
    if list(readings) != list(towns):
        raise ValueError(f"the notebook ran {list(readings)}, the table holds {list(towns)}")
    for name, town in towns.items():
        town["name"] = name
        town["celsius"] = readings[name]

    # The grid, from the box, with the formula main.py's comment documents.
    # Even degrees only, strictly inside the box, so no line sits on an edge.
    def x_of(longitude):
        return round((longitude - box["west"]) / (box["east"] - box["west"]) * width, 1)

    def y_of(latitude):
        return round((box["north"] - latitude) / (box["north"] - box["south"]) * height, 1)

    meridians = [{"degrees": lon, "x": x_of(lon)}
                 for lon in range(math.ceil(box["west"]), math.floor(box["east"]) + 1)
                 if lon % 2 == 0 and box["west"] < lon < box["east"]]
    parallels = [{"degrees": lat, "y": y_of(lat)}
                 for lat in range(math.ceil(box["south"]), math.floor(box["north"]) + 1)
                 if lat % 2 == 0 and box["south"] < lat < box["north"]]

    data = {
        "recorded": recorded,
        "map": {"width": width, "height": height, **box},
        "scale": scale,
        "hottest_colour": hottest,
        "towns": [towns[name] for name in towns],
        "grid": {"meridians": meridians, "parallels": parallels},
    }
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                   encoding="utf-8")
    print(f"{OUT.relative_to(UNIT)}: {len(towns)} towns, run at {recorded}")


if __name__ == "__main__":
    main()
