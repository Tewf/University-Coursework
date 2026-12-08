#!/usr/bin/env python3
"""Build the DrRacket page's figures from the folder's own Racket sources.

Run from the repository root:

    python3 Bachelor/SecondSemestreLanguage/DrRacket/web/build.py

Reads g1-td1.rkt (the region predicates of exercise 4) and g1-td4.rkt (the
naive fibonacci definition), and writes, next to this script:

    regions.json    one sampled grid per predicate, stored as row runs
    recursion.json  the call tree of fibonacci for n = 0..10, the call counts
                    up to n = 12, and the count for the file's own commented
                    example, (fibonacci 25)

Standard library only. The output is deterministic: rerunning the script
rewrites the same bytes.
"""
from __future__ import annotations

import json
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
WEB = Path(__file__).resolve().parent

# Two sampled planes. The float one centres its cells on the odd tenths, so
# every cell edge falls on an even tenth and the square, the octagon and the
# triangle all end exactly on their integer sides. The integer one centres its
# cells on the integer points, which Racket's remainder needs: it is defined
# on integers only, and the stripes predicate calls it.
FLOAT = (-10.4, 0.2)
INTEGER = (-10.5, 1.0)

# name in g1-td1.rkt -> (label on the page, sampling window). Every predicate
# of exercise 4 that takes the plane as its domain; exercise 5's rectangle
# overlap takes eight numbers and is not a region.
REGIONS = [
    ("areasquare", "Square", FLOAT),
    ("arecircle", "Circle", FLOAT),
    ("semiplane", "Half-plane", FLOAT),
    ("octogone", "Octagon", FLOAT),
    ("vertical", "Vertical stripes", INTEGER),
    ("recttriangle", "Right triangle", FLOAT),
]


# ------------------------------------------------------------------ reader

def tokenize(text: str) -> list[str]:
    """Split Racket source into parens and atoms, dropping ; comments."""
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == ";":
            while i < n and text[i] != "\n":
                i += 1
        elif c in "()":
            out.append(c)
            i += 1
        elif c.isspace():
            i += 1
        else:
            j = i
            while j < n and not text[j].isspace() and text[j] not in "();":
                j += 1
            out.append(text[i:j])
            i = j
    return out


def parse(text: str) -> list:
    """Parse into nested lists of atom strings."""
    forms: list = []
    stack: list[list] = []
    for tok in tokenize(text):
        if tok == "(":
            stack.append([])
        elif tok == ")":
            if not stack:
                raise ValueError("unbalanced )")
            done = stack.pop()
            (stack[-1] if stack else forms).append(done)
        else:
            (stack[-1] if stack else forms).append(tok)
    if stack:
        raise ValueError("unclosed (")
    return forms


def defines(forms: list) -> dict[str, tuple[list[str], list]]:
    """The (define (name params...) body) forms, name -> (params, body)."""
    out = {}
    for form in forms:
        if (isinstance(form, list) and len(form) == 3 and form[0] == "define"
                and isinstance(form[1], list) and form[1]
                and all(isinstance(t, str) for t in form[1])):
            out[form[1][0]] = (form[1][1:], form[2])
    return out


# ------------------------------------------------- evaluator for the subset

def _quot(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def _rem(a: int, b: int) -> int:
    return a - b * _quot(a, b)  # the sign follows the dividend, as in Racket


def evaluate(node, env: dict) -> object:
    """Evaluate the arithmetic-and-comparison subset TD1's predicates use."""
    if isinstance(node, str):
        if node in env:
            return env[node]
        try:
            return int(node)
        except ValueError:
            return float(node)
    head, args = node[0], node[1:]
    if head == "and":
        return all(evaluate(a, env) for a in args)
    if head == "or":
        return any(evaluate(a, env) for a in args)
    if head == "not":
        return not evaluate(args[0], env)
    vals = [evaluate(a, env) for a in args]
    if head == "+":
        return sum(vals)
    if head == "-" and len(vals) == 1:
        return -vals[0]
    if head == "-":
        return vals[0] - sum(vals[1:])
    if head == "*":
        p = 1
        for v in vals:
            p *= v
        return p
    if head == "<":
        return all(a < b for a, b in zip(vals, vals[1:]))
    if head == ">":
        return all(a > b for a, b in zip(vals, vals[1:]))
    if head == "remainder":
        return _rem(vals[0], vals[1])
    if head == "quotient":
        return _quot(vals[0], vals[1])
    raise ValueError(f"cannot evaluate {head!r}")


def build_regions() -> dict:
    path = UNIT / "g1-td1.rkt"
    text = path.read_text(encoding="utf-8")
    defs = defines(parse(text))
    regions = []
    for name, label, (lo, step) in REGIONS:
        if name not in defs:
            raise SystemExit(f"g1-td1.rkt no longer defines {name}")
        params, body = defs[name]
        line = text.index(f"(define ({name} ")  # pinned: the file must hold it
        regions.append({
            "name": name,
            "label": label,
            "params": params,
            "line": text[:line].count("\n") + 1,
            "lo": lo,
            "step": step,
            "n": n_of(lo, step),
            "runs": sample(body, params, lo, step),
        })
    return {"source": "g1-td1.rkt", "regions": regions}


def n_of(lo: float, step: float) -> int:
    """Cells across the window; every window is symmetric, lo to -lo."""
    return int(round(-2 * lo / step))


def sample(body, params: list[str], lo: float, step: float) -> list[list[int]]:
    """Runs [row, colFirst, colLast] of consecutive accepted cell centres."""
    n = n_of(lo, step)
    runs = []
    for r in range(n):
        run = None
        row_runs = []
        for c in range(n):
            env = {p: lo + (c + 0.5) * step if p == "x" else lo + (r + 0.5) * step
                   for p in params}
            if evaluate(body, env):
                if run is None:
                    run = [c, c]
                else:
                    run[1] = c
            elif run is not None:
                row_runs.append([r, run[0], run[1]])
                run = None
        if run is not None:
            row_runs.append([r, run[0], run[1]])
        runs.extend(row_runs)
    return runs


# ------------------------------------------------------------ fibonacci

# The definition of fibonacci in g1-td4.rkt, as the reader parses it. The
# build refuses to write a tree the file no longer defines this way.
FIBONACCI = ["define", ["fibonacci", "n"],
             ["cond",
              [["=", "n", "0"], "0"],
              [["=", "n", "1"], "1"],
              ["else", ["+", ["fibonacci", ["-", "n", "1"]],
                        ["fibonacci", ["-", "n", "2"]]]]]]

TREE_MAX_N = 10   # 177 calls: still readable as one dot per call
COUNTS_MAX_N = 12


def build_recursion() -> dict:
    path = UNIT / "g1-td4.rkt"
    text = path.read_text(encoding="utf-8")
    defs = defines(parse(text))
    if defs.get("fibonacci") is None:
        raise SystemExit("g1-td4.rkt no longer defines fibonacci")
    params, body = defs["fibonacci"]
    if params != ["n"] or body != FIBONACCI[2]:
        raise SystemExit("g1-td4.rkt defines fibonacci another way; "
                         "web/build.py must be looked at again")

    trees = [expand(n) for n in range(TREE_MAX_N + 1)]

    def calls(n: int) -> int:
        a, b = 1, 1  # calls(0), calls(1)
        for _ in range(n - 1):
            a, b = b, 1 + a + b
        return b if n > 0 else a

    def fib(n: int) -> int:
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a

    for n, tree in enumerate(trees):
        if len(tree) != calls(n):
            raise SystemExit(f"tree of n={n} disagrees with the call count")

    # the file's own commented example, (fibonacci 25), must still be there
    if "(fibonacci 25)" not in text:
        raise SystemExit("g1-td4.rkt no longer shows the (fibonacci 25) example")

    return {
        "source": "g1-td4.rkt",
        "function": "fibonacci",
        "treeMaxN": TREE_MAX_N,
        "trees": trees,
        "counts": [[n, calls(n)] for n in range(COUNTS_MAX_N + 1)],
        "noted": {"n": 25, "calls": calls(25), "value": fib(25)},
    }


def expand(top: int) -> list[list]:
    """The call tree of fibonacci(top): [depth, x, n, value, parent].

    x is the in-order leaf index (a float at internal nodes, the mean of the
    children), so the page lays the tree out without another pass.
    """
    nodes: list[list] = []
    counter = 0

    def walk(n: int, depth: int, parent: int) -> int:
        nonlocal counter
        idx = len(nodes)
        nodes.append([depth, 0, n, n, parent])
        if n <= 1:
            x = counter
            counter += 1
            value = n
        else:
            left = walk(n - 1, depth + 1, idx)
            right = walk(n - 2, depth + 1, idx)
            value = nodes[left][3] + nodes[right][3]
            x = (nodes[left][1] + nodes[right][1]) / 2
        nodes[idx][1] = x
        nodes[idx][3] = value
        return idx

    walk(top, 0, -1)
    return nodes


# ------------------------------------------------------------------ write

def write(name: str, data: dict) -> None:
    path = WEB / name
    path.write_text(json.dumps(data, separators=(",", ":"), sort_keys=True) + "\n",
                    encoding="utf-8")


if __name__ == "__main__":
    write("regions.json", build_regions())
    write("recursion.json", build_recursion())
    print("wrote regions.json and recursion.json from the DrRacket sources")
