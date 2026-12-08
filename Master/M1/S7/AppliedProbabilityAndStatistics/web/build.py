"""Rebuild web/kriging.json, the data the course page draws, from the folder's own files.

Run from the repository root (paths are resolved from this file, so the cwd
only decides where the command is typed):

    python3 Master/M1/S7/AppliedProbabilityAndStatistics/web/build.py

Standard library only: everything numpy and scipy did in the labs is rebuilt
here in plain Python, bit for bit where it matters.

The chain, and why each link is exact:

- The 1000 EnergyPlus runs come from Lab3-kriging-surrogate-model/handout/out_py.csv.
- The train/test split is the notebooks' own: `np.random.default_rng(seed=42)`
  then `rng.choice(1000, 150, replace=False)`. Generator.choice without
  replacement is Floyd's algorithm over j = 850..999 drawing
  `rng.integers(0, j + 1)`, so only the ORDER of the training rows depends on
  the shuffle choice appends, not the set, and a kriging fit is invariant to
  the order of its rows up to floating-point summation. The draws are
  reproduced exactly: PCG64 (XSL-RR 128/64) seeded by SeedSequence(42), and
  Generator.integers for a bound under 2^32 is Lemire's multiply-shift
  `v = (h * n) >> 32` with rejection, on the 32-bit halves of each 64-bit
  word, low half first. The two starting words below are
  default_rng(42).bit_generator.state; the construction was checked against
  numpy 2.5.1, the env that executed the notebooks (every integers() output
  and the whole 150-row set matched).
- The covariance parameters (range, nugget ratio) are not refitted: they are
  parsed from the executed notebooks' saved outputs, the maximum-likelihood
  estimates the labs ended with.
- The kriging itself is ordinary kriging as lab3/kriging.py defines it: an
  exponential correlation with a nugget, a generalised-least-squares mean, one
  Cholesky factor of the training correlation matrix.
- The script then asserts its own RMSE and R-squared against the values the
  notebooks printed, so a silent divergence anywhere in the chain fails the
  build instead of the page.
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
LAB3 = UNIT / "Lab3-kriging-surrogate-model"
RUNS = LAB3 / "handout" / "out_py.csv"
OUT = Path(__file__).resolve().parent / "kriging.json"

SEED_STATE = 0xCEA44F6798798F2AACBC7C9D68860AC8  # PCG64 state seeded by SeedSequence(42)
SEED_INC = 0xFA505436C9A8416E66CAF2E28D25ABFF
PCG_MULT = 0x2360ED051FC65DA44385DF649FCCF645
M64 = (1 << 64) - 1

# The eight inputs of the simulator, with the labels the page shows: a short
# one for the bars, and the phrase the handout itself uses. The widths of the
# short labels are sized for the bar chart's label gutter.
INPUTS = [
    ("ConcreteThickness~Value", "Concrete", "the concrete thickness"),
    ("GlassWoolThickness~Value", "Insulation", "the insulation thickness"),
    ("BuildingOrientation~Value", "Orientation", "the orientation"),
    ("Change_temperature~Consigne_Base", "Daytime", "the daytime heating setpoint"),
    ("Change_temperature~Consigne_Reduit", "Night", "the night setback"),
    ("Change_temperature~Consigne_Reduit_Long", "Extended", "the extended setback"),
    ("Climate_change~EPWFile", "Weather", "the weather file"),
    ("Infiltration~AirFlowRate", "Leakage", "the air leakage"),
]

# One entry per output: the notebook that measured it and the label the page shows.
OUTPUTS = [
    ("Life_Cycle_Cost", "TP3-life-cycle-cost.ipynb", "Life-cycle cost"),
    ("Life_Cycle_Assessment", "TP3-life-cycle-assessment.ipynb", "Life-cycle assessment"),
    ("Thermal_Comfort", "TP3-thermal-comfort.ipynb", "Thermal comfort"),
]


# --------------------------------------------------------------------------- rng


class Pcg64:
    """PCG64 (XSL-RR 128/64) as numpy's default_rng uses it, in plain integers."""

    def __init__(self, state: int, inc: int) -> None:
        self.state, self.inc = state, inc

    def next64(self) -> int:
        self.state = (self.state * PCG_MULT + self.inc) & ((1 << 128) - 1)
        xorshifted = (self.state >> 64) ^ (self.state & M64)
        rot = (self.state >> 122) & 63
        return ((xorshifted >> rot) | (xorshifted << (64 - rot))) & M64


class Halves:
    """The 32-bit halves of the PCG64 stream, low half of each word first."""

    def __init__(self, words: int) -> None:
        pcg = Pcg64(SEED_STATE, SEED_INC)
        self.halves: list[int] = []
        for _ in range(words):
            w = pcg.next64()
            self.halves.extend((w & 0xFFFFFFFF, w >> 32))
        self.pos = 0

    def integer(self, n: int) -> int:
        """One draw of Generator.integers(0, n) for n < 2**32: Lemire multiply-shift."""
        threshold = (1 << 32) % n
        while True:
            h = self.halves[self.pos]
            self.pos += 1
            m = h * n
            if (m & 0xFFFFFFFF) >= threshold:
                return m >> 32


def training_rows(n_rows: int, n_train: int) -> set[int]:
    """The training rows of split_train_test: Floyd's algorithm, as Generator.choice does it."""
    rng = Halves(n_train + 8)  # 150 draws, one half each; a margin for rejections
    chosen: set[int] = set()
    for j in range(n_rows - n_train, n_rows):
        t = rng.integer(j + 1)
        chosen.add(j if t in chosen else t)
    return chosen


# ------------------------------------------------------------------------- table


def load_runs() -> tuple[list[str], list[list[float]]]:
    with RUNS.open(encoding="utf-8") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    return head, [[float(v) for v in row] for row in body]


def pearson(a: list[float], b: list[float]) -> float:
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    va = sum((x - ma) ** 2 for x in a)
    vb = sum((y - mb) ** 2 for y in b)
    return cov / math.sqrt(va * vb)


def correlation_ratio(x: list[float], y: list[float], slices: int = 10) -> float:
    """Eta squared: the share of the variance of y explained by its mean within equal-count slices of x.

    The slices cut on ranks, as pandas qcut on rank(method="first") does, so
    each holds the same count of rows whatever the distribution of x.
    """
    order = sorted(range(len(x)), key=lambda i: (x[i], i))  # stable: ties keep file order
    n = len(y)
    my = sum(y) / n
    total = sum((v - my) ** 2 for v in y) / n
    between = 0.0
    for s in range(slices):
        rows = order[s * n // slices:(s + 1) * n // slices]
        ms = sum(y[i] for i in rows) / len(rows)
        between += len(rows) * (ms - my) ** 2 / n
    return between / total


# ---------------------------------------------------------------------- notebooks


def notebook_text(path: Path) -> str:
    nb = json.loads(path.read_text(encoding="utf-8"))
    chunks = []
    for cell in nb["cells"]:
        for out in cell.get("outputs", []):
            if out.get("output_type") == "stream":
                chunks.append("".join(out.get("text", [])))
    return "\n".join(chunks)


def parse_notebook(path: Path, target: str) -> dict:
    text = notebook_text(path)
    what = f"Two most correlated inputs with {target}:"
    at = text.index(what) + len(what)
    inputs = re.findall(r"\n\s+(\S+)\s+\(corr", text[at:at + 400])[:2]
    lam, nug = re.search(r"Estimated range lambda0 = ([\d.]+), nugget ratio p0 = ([\d.]+)", text).groups()
    rmse = re.search(rf"RMSE on the 850 held-out simulations: ([\d.]+)", text).group(1)
    r2 = re.search(rf"R\^2 on the 850 held-out simulations: ([\d.]+)", text).group(1)
    # the printed correlation Series: one "name value" line per input, sorted by |corr|
    printed = re.findall(r"\n(\S+)\s+(-?\d+\.\d+)(?=\n)", text)
    correlations = [(name, float(v)) for name, v in printed if name != "dtype:"][:8]
    if len(inputs) != 2 or len(correlations) != 8:
        raise ValueError(f"{path.name}: could not parse the saved outputs")
    return {"inputs": inputs, "range": float(lam), "nugget": float(nug),
            "rmse": float(rmse), "r2": float(r2), "correlations": correlations}


# ----------------------------------------------------------------------- kriging


def cholesky(matrix: list[list[float]]) -> list[list[float]]:
    n = len(matrix)
    L = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = matrix[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
            L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
    return L


def cho_solve(L: list[list[float]], b: list[float]) -> list[float]:
    n = len(L)
    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(L[i][k] * y[k] for k in range(i))) / L[i][i]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(L[k][i] * x[k] for k in range(i + 1, n))) / L[i][i]
    return x


def kriging_predictions(train_x: list[list[float]], train_y: list[float],
                        test_x: list[list[float]], rng: float, nugget: float) -> list[float]:
    """Ordinary kriging means at test_x, the predictor of lab3/kriging.py in plain Python."""
    n = len(train_x)
    R = [[(1.0 - nugget) * math.exp(-math.dist(a, b) / rng) for b in train_x] for a in train_x]
    for i in range(n):
        R[i][i] = 1.0
    L = cholesky(R)
    ones = [1.0] * n
    Ry, R1 = cho_solve(L, train_y), cho_solve(L, ones)
    mean = sum(a * b for a, b in zip(R1, train_y)) / sum(R1)
    weights = [a - mean * b for a, b in zip(Ry, R1)]
    predictions = []
    for x in test_x:
        k = [(1.0 - nugget) * math.exp(-math.dist(x, t) / rng) for t in train_x]
        predictions.append(mean + sum(ki * w for ki, w in zip(k, weights)))
    return predictions


def scores(predicted: list[float], observed: list[float]) -> tuple[float, float]:
    """(RMSE, R squared) as lab3/validation.py defines them, on the test rows."""
    n = len(observed)
    rmse = math.sqrt(sum((p - o) ** 2 for p, o in zip(predicted, observed)) / n)
    mo = sum(observed) / n
    sst = sum((o - mo) ** 2 for o in observed)
    r2 = 1 - sum((p - o) ** 2 for p, o in zip(predicted, observed)) / sst
    return rmse, r2


# --------------------------------------------------------------------------- main


def main() -> int:
    head, data = load_runs()
    col = {name: i for i, name in enumerate(head)}
    n = len(data)
    train = training_rows(n, 150)
    test = [i for i in range(n) if i not in train]
    if len(train) != 150 or len(test) != 850:
        raise SystemExit(f"split is {len(train)}+{len(test)}, expected 150+850")

    outputs, per_output_inputs = [], {}
    labels = {name: label for name, _, label in INPUTS}
    for column, notebook, label in OUTPUTS:
        parsed = parse_notebook(LAB3 / "solution" / notebook, column)
        ix = [col[v] for v in parsed["inputs"]]
        # standardisation fitted on the training rows only, ddof=1
        stats = []
        for j in ix:
            vals = [data[r][j] for r in sorted(train)]
            m = sum(vals) / len(vals)
            sd = math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1))
            stats.append((m, sd))
        train_x = [[(data[r][j] - m) / sd for j, (m, sd) in zip(ix, stats)] for r in sorted(train)]
        train_y = [data[r][col[column]] for r in sorted(train)]
        test_x = [[(data[r][j] - m) / sd for j, (m, sd) in zip(ix, stats)] for r in test]
        test_y = [data[r][col[column]] for r in test]

        predicted = kriging_predictions(train_x, train_y, test_x, parsed["range"], parsed["nugget"])
        rmse, r2 = scores(predicted, test_y)
        if round(r2, 3) != parsed["r2"] or abs(rmse - parsed["rmse"]) > 0.2:
            raise SystemExit(
                f"{column}: rebuilt RMSE {rmse:.1f} / R2 {r2:.3f} against the notebook's "
                f"{parsed['rmse']:.1f} / {parsed['r2']:.3f}; the chain diverged")

        points = [[round(o, 3), round(p, 3)] for o, p in zip(test_y, predicted)]
        outputs.append({
            "key": column, "label": label, "column": column, "notebook": notebook,
            "inputs": parsed["inputs"],
            "input_labels": [labels[v] for v in parsed["inputs"]],
            "range": parsed["range"], "nugget": parsed["nugget"],
            "r2": round(r2, 4), "rmse": round(rmse, 2),
            "r2_display": f"{parsed['r2']:.3f}", "rmse_display": f"{parsed['rmse']:.1f}",
            "n_train": 150, "n_test": 850,
            "points": points,
        })
        per_output_inputs[column] = parsed

    # the ranking of the eight inputs, per output, checked against what the notebooks printed
    inputs_json = {}
    for column, _, _ in OUTPUTS:
        y = [row[col[column]] for row in data]
        rows = []
        for name, short, _ in INPUTS:
            x = [row[col[name]] for row in data]
            rows.append({"column": name, "label": short, "used": name in per_output_inputs[column]["inputs"],
                         "corr": round(pearson(x, y), 4), "ratio": round(correlation_ratio(x, y), 4)})
        printed = dict(per_output_inputs[column]["correlations"])
        for row in rows:
            if row["column"] in printed and abs(row["corr"] - printed[row["column"]]) > 1e-3:
                raise SystemExit(f"{column}: correlation of {row['column']} rebuilt at {row['corr']}, "
                                 f"notebook printed {printed[row['column']]}")
        inputs_json[column] = rows

    # the comfort against the daytime setpoint: every run, plus the means of the ten setpoint tenths
    xcol, ycol = col["Change_temperature~Consigne_Base"], col["Thermal_Comfort"]
    xs = [row[xcol] for row in data]
    ys = [row[ycol] for row in data]
    order = sorted(range(n), key=lambda i: (xs[i], i))
    deciles = []
    for s in range(10):
        rows = order[s * n // 10:(s + 1) * n // 10]
        deciles.append([round(sum(xs[i] for i in rows) / len(rows), 3),
                        round(sum(ys[i] for i in rows) / len(rows), 3)])

    payload = {
        "runs": str(RUNS.relative_to(UNIT)),
        "notebooks": str((LAB3 / "solution").relative_to(UNIT)),
        "split": {"seed": 42, "n_train": 150, "n_test": 850},
        "outputs": outputs,
        "inputs": inputs_json,
        "hump": {
            "x": "Change_temperature~Consigne_Base", "x_label": "Daytime heating setpoint (°C)",
            "y": "Thermal_Comfort", "y_label": "Thermal comfort",
            "corr": round(pearson(xs, ys), 4), "ratio": round(correlation_ratio(xs, ys), 4),
            "points": [[round(x, 3), round(y, 3)] for x, y in zip(xs, ys)],
            "deciles": deciles,
        },
    }
    OUT.write_text(json.dumps(payload, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(UNIT)}: {len(outputs)} outputs, "
          f"{len(outputs[0]['points'])} held-out points each, split and scores checked against the notebooks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
