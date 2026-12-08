#!/usr/bin/env python3
"""Build web/results.json for the OPL page, from the folder's own files only.

Two sources, both tracked in the repository:

* the recorded run of each practical's check script, as Quarto rendered it in
  `solution-explained/_book/sections/*/section.html` (first stdout block:
  status, optimum, solution, and the re-derivation without a solver);
* the OPL models in `solution/*.mod` (sense, integer or continuous, and, for
  the models with two decisions, the rows and objective of the program).

The geometry of the two-decision models is not copied from any drawing: the
rows are parsed from the .mod, the feasible polygon is computed from them, and
the vertex enumeration must reproduce the optimum the check script measured,
or the build fails. Numbers are never retyped by hand.

Run from the repository root: python3 Master/M1/S7/OperationsResearch/OPL/web/build.py
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
WEB = UNIT / "web"

# The practicals whose model has exactly two continuous decisions, so its
# feasible region fits in a plane and can be drawn and explored.
REGION_FOLDERS = ("07-jam", "11-cocktail", "13-garden-sensitivity", "16-vitamins-q2")

TOL = 1e-6
NUM = r"-?\d[\d,]*(?:\.\d+)?"

POINT_PATTERNS = [
    r"xR = ({NUM}) pots, xS = ({NUM}) pots",
    r"x = \(\s*({NUM})[ ,]+\s*({NUM})\s*\)",
    r"w_A = ({NUM}), w_C = ({NUM})",
]
POINT_PATTERNS = [p.format(NUM=NUM) for p in POINT_PATTERNS]


def clean_number(raw):
    return float(raw.replace(",", ""))


def first_stdout(folder):
    """The first stdout block of the practical's rendered check run."""
    books = sorted((folder / "solution-explained" / "_book" / "sections").glob("*/section.html"))
    if not books:
        raise SystemExit(f"no rendered section for {folder.name}")
    text = books[0].read_text(encoding="utf-8")
    m = re.search(r'<div class="cell-output cell-output-stdout">\s*<pre><code>(.*?)</code></pre>',
                  text, re.S)
    if not m:
        raise SystemExit(f"no recorded output for {folder.name}")
    return m.group(1)


def parse_optimum(text):
    """(value, unit, the recorded line) for the first optimum in the run."""
    for line in text.splitlines():
        m = (re.search(rf"optimum\s+({NUM})", line)
             or re.search(rf"objective \(HiGHS\)\s*=\s*({NUM})", line))
        if m:
            rest = line[m.end():].strip()
            unit = re.split(r"[,(]", rest)[0].strip()
            return clean_number(m.group(1)), unit, line.strip()
    raise SystemExit("no optimum line in the recorded run")


def _first_number_after(line, word):
    tail = line[line.lower().find(word):]
    m = re.search(rf"({NUM})", tail)
    return clean_number(m.group(1)) if m else None


def parse_recheck(text):
    """(value, how) of the second method, the one that uses no solver."""
    for line in text.splitlines():
        low = line.lower()
        if "recomput" in low:
            return _first_number_after(line, "recomput"), "recomputed from the solution values"
        if "dynamic programme" in low:
            return _first_number_after(line, "optimum"), "dynamic programme"
        if "enumeration" in low:
            return _first_number_after(line, "cheapest") or _first_number_after(line, "side"), "enumeration"
        if "bound" in low and "at least" in low:
            return _first_number_after(line, "at least"), "lower bound"
    return None, None


def strip_comments(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"//[^\n]*", " ", text)


def primary_mod(folder):
    mods = sorted((folder / "solution").glob("*.mod"))
    if not mods:
        raise SystemExit(f"no model for {folder.name}")
    return mods[0]


def mod_facts(text):
    sense = "maximize" if re.search(r"\bmaximize\b", text) else "minimize"
    has_int = bool(re.search(r"\bdvar\s+int\b", text))
    has_bool = bool(re.search(r"\bdvar\s+(?:boolean|binary)\b", text))
    has_float = bool(re.search(r"\bdvar\s+float", text))
    kind = "linear"
    if (has_int or has_bool) and has_float:
        kind = "mixed integer"
    elif has_int or has_bool:
        kind = "integer"
    return sense, kind


def var_notes(raw, keys):
    """What each decision is, from the model's own comments.

    Three shapes of comment, all present in these models: the note on the
    dvar line itself, one note per index ('x[1]: ..., x[2]: ...'), and one
    note shared by every index of an array ('w[v]: ...' or 'x[1], x[2]: ...').
    """
    notes = {}
    comments = "\n".join(re.findall(r"//[^\n]*", raw))
    for m in re.finditer(r"\bdvar\s+float\+\s+(\w+)\s*(?:\[[^\]]*\])?\s*;[ \t]*//([^\n]*)", raw):
        for key in (k for k in keys if k.split("[")[0] == m.group(1)):
            notes[key] = m.group(2).strip()
    for m in re.finditer(r"(\w+)\[(\d)\]\s*,\s*(?:\w+\[\d\]\s*,\s*)*\w+\[\d\]\s*:\s*([^\n]+)", comments):
        for key in (k for k in keys if k.split("[")[0] == m.group(1)):
            notes[key] = _note_text(m.group(3))
    for m in re.finditer(r"(\w+)\[(\d)\]\s*:\s*([^,\n]+)", comments):
        notes[f"{m.group(1)}[{m.group(2)}]"] = _note_text(m.group(3))
    for m in re.finditer(r"(\w+)\[v\]\s*:\s*([^\n]+)", comments):
        for key in (k for k in keys if k.split("[")[0] == m.group(1)):
            notes[key] = _note_text(m.group(2))
    return notes


def _note_text(text):
    return re.split(r"\(", text.strip())[0].strip().rstrip(",").strip()


def _trim(v):
    v = round(float(v), 6)
    return int(v) if v == int(v) else v


def _product(nums):
    out = 1.0
    for n in nums:
        out *= n
    return out


def read_title(folder):
    m = re.search(r"^# (.+)$", (folder / "README.md").read_text(encoding="utf-8"), re.M)
    if not m:
        raise SystemExit(f"no title in {folder.name}/README.md")
    return m.group(1).strip()


# ---------------------------------------------------------------- the .mod reader

class Model:
    """The subset of OPL these models use: float arrays, ranges, dvar float+,
    one min/max objective, and rows of linear terms, plain or under a forall."""

    def __init__(self, path):
        self.path = path
        raw = path.read_text(encoding="utf-8")
        text = strip_comments(raw)
        self.ints = {n: int(v) for n, v in re.findall(r"\bint\s+(\w+)\s*=\s*(\d+)", text)}
        self.ranges = self._ranges(text)
        self.arrays = {}
        for name, body in re.findall(r"\bfloat\s+(\w+)\s*\[[^\]]*\]\s*\[[^\]]*\]\s*=\s*(\[.*?\])\s*;",
                                     text, re.S):
            self.arrays[name] = json.loads(body)
        for name, body in re.findall(r"\bfloat\s+(\w+)\s*\[[^\]]*\]\s*=\s*(\[.*?\])\s*;",
                                     text, re.S):
            if name not in self.arrays:
                self.arrays[name] = json.loads(body)
        self.vars = []  # ordered decision keys: ["xR", "xS"] or ["x[1]", "x[2]"]
        for name, index in re.findall(r"\bdvar\s+float\+\s+(\w+)\s*(\[[^\]]*\])?\s*;", text):
            if index:
                n = self._size(index[1:-1])
                self.vars += [f"{name}[{i}]" for i in range(1, n + 1)]
            else:
                self.vars.append(name)
        if len(self.vars) != 2:
            raise SystemExit(f"{path.name}: {len(self.vars)} decisions, two expected")
        self.notes = var_notes(raw, self.vars)
        m = re.search(r"\b(minimize|maximize)\s+(.*?)\s*;", text, re.S)
        self.sense = m.group(1)
        coefs, _ = self._linear(m.group(2), {})
        self.objective = [coefs.get(v, 0.0) for v in self.vars]
        self.rows = self._rows(text)

    def _ranges(self, text):
        out = {}
        for name, lo, hi in re.findall(r"\brange\s+(\w+)\s*=\s*([\w.+ -]+?)\s*\.\.\s*([\w.+ -]+?)\s*;", text):
            out[name] = self._value(hi) - self._value(lo) + 1
        return out

    def _value(self, token):
        token = token.strip()
        if token in self.ints:
            return self.ints[token]
        return int(float(token))

    def _size(self, index_text):
        if ".." not in index_text:
            return self.ranges[index_text.strip()]
        lo, hi = (t.strip() for t in index_text.split("..", 1))
        return self._value(hi) - self._value(lo) + 1

    def _atom(self, token, env):
        """number | array cell | decision variable -> ('num', v) or ('var', key)."""
        token = token.strip()
        if re.fullmatch(r"-?\d[\d.]*", token):
            return ("num", float(token))
        m = re.fullmatch(r"(\w+)\[([\w ]+)\](?:\[([\w ]+)\])?", token)
        if m:
            name, i, j = m.groups()
            i = env.get(i.strip(), i.strip())
            if j is None:
                if name in self.arrays:
                    return ("num", float(self.arrays[name][int(i) - 1]))
                return ("var", f"{name}[{i}]")
            j = env.get(j.strip(), j.strip())
            return ("num", float(self.arrays[name][int(i) - 1][int(j) - 1]))
        if token in self.vars:
            return ("var", token)
        raise SystemExit(f"{self.path.name}: cannot read {token!r}")

    def _terms(self, expr, env):
        """A plus-separated expression of terms -> ({var: coef}, constant)."""
        coefs, const = {}, 0.0
        for term in re.split(r"\s*\+\s*", expr.strip()):
            atoms = [self._atom(p, env) for p in term.split("*")]
            nums = [v for kind, v in atoms if kind == "num"]
            vs = [v for kind, v in atoms if kind == "var"]
            if not vs:
                const += _product(nums)
            elif len(vs) == 1:
                coefs[vs[0]] = coefs.get(vs[0], 0.0) + _product(nums or [1.0])
            else:
                raise SystemExit(f"{self.path.name}: term {term!r} has two variables")
        return coefs, const

    def _linear(self, expr, env):
        """Optionally a sum(...) over a range, then terms -> ({var: coef}, const)."""
        m = re.match(r"\s*sum\s*\(\s*(\w+)\s+in\s+(\w+)\s*\)\s*(.*)", expr, re.S)
        if m:
            var, set_name, rest = m.groups()
            coefs, const = {}, 0.0
            for i in range(1, self.ranges[set_name] + 1):
                c, k = self._terms(rest, dict(env, **{var: str(i)}))
                for key, value in c.items():
                    coefs[key] = coefs.get(key, 0.0) + value
                const += k
            return coefs, const
        return self._terms(expr, env)

    def _rows(self, text):
        rows = []
        block = re.search(r"\bsubject to\s*\{(.*?)\n\}", text, re.S)
        body = block.group(1) if block else text
        pattern = (r"(?:forall\s*\(\s*(\w+)\s+in\s+(\w+)\s*\)\s*)?"
                   r"(\w+)\s*:\s*(.+?)\s*(<=|>=|=)\s*(.+?)\s*;")
        for forall_var, set_name, name, lhs, op, rhs in re.findall(pattern, body, re.S):
            bindings = [{}]
            if forall_var:
                bindings = [{forall_var: str(i)} for i in range(1, self.ranges[set_name] + 1)]
            for k, env in enumerate(bindings, 1):
                left, lconst = self._linear(lhs, env)
                right, rconst = self._linear(rhs, env)
                a = [left.get(v, 0.0) - right.get(v, 0.0) for v in self.vars]
                # a forall repeats one named row per index; number them apart
                label = name if len(bindings) == 1 else f"{name} {k}"
                rows.append({"name": label, "a": a, "op": op, "rhs": rconst - lconst})
        return rows

    def term_text(self, coefs):
        parts = []
        for v, c in zip(self.vars, coefs):
            c = _trim(c)
            parts.append(v if c == 1 else (f"{c}{v}" if c else None))
        return " + ".join(p for p in parts if p) or "0"


# ---------------------------------------------------------------- the geometry

def clip(points, a, b, c, keep_le):
    """Sutherland-Hodgman: keep the side of a*x + b*y <= c (or >= when not keep_le)."""
    def inside(p):
        v = a * p[0] + b * p[1] - c
        return v <= TOL if keep_le else v >= -TOL

    def cross(p, q):
        dp = a * p[0] + b * p[1] - c
        dq = a * q[0] + b * q[1] - c
        t = dp / (dp - dq)
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))

    out, n = [], len(points)
    for i in range(n):
        p, q = points[i], points[(i + 1) % n]
        if inside(p):
            out.append(p)
            if not inside(q):
                out.append(cross(p, q))
        elif inside(q):
            out.append(cross(p, q))
    return out


def polygon(rows):
    """The feasible region of the two-decision model, as a closed polygon."""
    limit = 1.5 * max([abs(r["rhs"]) for r in rows] + [10.0])
    pts = [(0.0, 0.0), (limit, 0.0), (limit, limit), (0.0, limit)]
    for r in rows:
        a, b = (r["a"] + [0.0, 0.0])[:2]
        if r["op"] in ("<=", "="):
            pts = clip(pts, a, b, r["rhs"], True)
        if r["op"] in (">=", "="):
            pts = clip(pts, a, b, r["rhs"], False)
        if not pts:
            return []
    return pts


def feasible(rows, point):
    x, y = point
    for r in rows:
        a, b = (r["a"] + [0.0, 0.0])[:2]
        v = a * x + b * y - r["rhs"]
        if r["op"] == "<=" and v > 1e-6:
            return False
        if r["op"] == ">=" and v < -1e-6:
            return False
        if r["op"] == "=" and abs(v) > 1e-6:
            return False
    return True


def region_entry(folder, stdout):
    model = Model(primary_mod(folder))
    poly = polygon(model.rows)
    if len(poly) < 3:
        raise SystemExit(f"{folder.name}: empty feasible region")
    optimum, unit, line = parse_optimum(stdout)
    point = None
    for pattern in POINT_PATTERNS:
        m = re.search(pattern, stdout)
        if m:
            point = (float(m.group(1)), float(m.group(2)))
            break
    if point is None:
        raise SystemExit(f"{folder.name}: no solution point in the recorded run")

    def z(p):
        return sum(c * v for c, v in zip(model.objective, p))

    best = (max if model.sense == "maximize" else min)(z(p) for p in poly)
    scale = max(1.0, abs(optimum))
    if abs(best - optimum) > 1e-4 * scale:
        raise SystemExit(f"{folder.name}: vertex enumeration gives {best}, run says {optimum}")
    if abs(z(point) - optimum) > 1e-4 * scale:
        raise SystemExit(f"{folder.name}: the recorded point values the objective at {z(point)}")
    if not feasible(model.rows, point):
        raise SystemExit(f"{folder.name}: the recorded point breaks a row")
    return {
        "id": folder.name[:2],
        "folder": folder.name,
        "title": read_title(folder),
        "model": f"solution/{primary_mod(folder).name}",
        "vars": [{"key": v, "note": model.notes.get(v, "")} for v in model.vars],
        "sense": model.sense,
        "objective": [_trim(c) for c in model.objective],
        "objective_text": model.term_text(model.objective),
        "rows": [
            {"name": r["name"], "a": [_trim(c) for c in r["a"]], "op": r["op"],
             "rhs": _trim(r["rhs"]), "text": f"{model.term_text(r['a'])} {r['op']} {_trim(r['rhs'])}"}
            for r in model.rows
        ],
        "optimum_point": [_trim(point[0]), _trim(point[1])],
        "optimum": _trim(optimum),
        "unit": unit,
        "status_line": line,
        "vertices": [[_trim(p[0]), _trim(p[1])] for p in poly],
    }


# ---------------------------------------------------------------- the ledger

def main():
    folders = sorted(p for p in UNIT.iterdir()
                     if p.is_dir() and re.fullmatch(r"\d{2}-", p.name[:3]))
    exercises = []
    for folder in folders:
        stdout = first_stdout(folder)
        optimum, unit, line = parse_optimum(stdout)
        recheck, how = parse_recheck(stdout)
        if recheck is None:
            raise SystemExit(f"{folder.name}: no second method found in the recorded run")
        if _trim(recheck) != _trim(optimum):
            raise SystemExit(f"{folder.name}: second method gives {recheck}, run says {optimum}")
        sense, kind = mod_facts(strip_comments(primary_mod(folder).read_text(encoding="utf-8")))
        exercises.append({
            "id": folder.name[:2],
            "folder": folder.name,
            "title": read_title(folder),
            "model": f"solution/{primary_mod(folder).name}",
            "sense": sense,
            "kind": kind,
            "optimum": _trim(optimum),
            "unit": unit,
            "status_line": line,
            "recheck": _trim(recheck),
            "recheck_how": how,
        })
    regions = [region_entry(UNIT / name, first_stdout(UNIT / name)) for name in REGION_FOLDERS]
    WEB.mkdir(exist_ok=True)
    out = WEB / "results.json"
    out.write_text(json.dumps({"exercises": exercises, "regions": regions}, indent=1) + "\n",
                   encoding="utf-8")
    print(f"{out.relative_to(UNIT.parent.parent)}: {len(exercises)} exercises, "
          f"{len(regions)} drawn regions")


if __name__ == "__main__":
    sys.exit(main())
