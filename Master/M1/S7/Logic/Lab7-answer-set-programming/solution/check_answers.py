"""Rerun every number in answers.md, and recompute the countable ones without clingo.

Run from this folder, in the m1ai environment:  python check_answers.py
Prints one line per check and exits non-zero if any fails. A check compares clingo's
result with the expected value and, where the problem is small enough, with a brute
force that shares no code with the .lp files, so a wrong encoding cannot pass.
"""
import json
import subprocess
import sys
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
failures = []


def clingo(*args):
    """Run clingo on `args` in this folder and return its JSON report as a dict."""
    done = subprocess.run(["clingo", *args, "--outf=2"], cwd=HERE, capture_output=True, text=True)
    return json.loads(done.stdout)


def answer_sets(*files, models=0, extra=()):
    """Return (result string, list of answer sets as frozensets of atom strings)."""
    report = clingo(*files, str(models), *extra)
    witnesses = report["Call"][-1].get("Witnesses", [])
    return report["Result"], [frozenset(w["Value"]) for w in witnesses]


def count(*files, extra=()):
    """Return the number of answer sets of the program made of `files`."""
    return clingo(*files, "0", "-q", *extra)["Models"]["Number"]


def ground_text(*files, extra=()):
    """Return the ground program of `files` as clingo --text prints it, in lines."""
    done = subprocess.run(["clingo", *files, *extra, "--text"], cwd=HERE, capture_output=True, text=True)
    return done.stdout.splitlines()


def check(label, got, expected):
    """Record and print whether `got` equals `expected`."""
    ok = got == expected
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {got}" + ("" if ok else f" (expected {expected})"))
    if not ok:
        failures.append(label)


def colourings(n_nodes, edges, n_colours):
    """Count the proper colourings of a graph by trying every assignment."""
    return sum(
        all(c[a - 1] != c[b - 1] for a, b in edges)
        for c in product(range(n_colours), repeat=n_nodes)
    )


def schedules(drop=0):
    """Yield every schedule of exercise 4 as {talk: (room, slot)}, one constraint optionally off."""
    speaker = dict(t1="ann", t2="ann", t3="bob", t4="carl", t5="bob")
    audience = dict(t1=80, t2=30, t3=50, t4=120, t5=20)
    capacity = dict(r1=150, r2=40)
    talks = list(speaker)
    places = list(product(capacity, (1, 2, 3)))
    for choice in product(places, repeat=len(talks)):
        at = dict(zip(talks, choice))
        pairs = [(a, b) for a in talks for b in talks if a < b]
        if drop != 1 and any(at[a] == at[b] for a, b in pairs):
            continue
        if drop != 2 and any(audience[t] > capacity[at[t][0]] for t in talks):
            continue
        if drop != 3 and any(speaker[a] == speaker[b] and at[a][1] == at[b][1] for a, b in pairs):
            continue
        yield at


def queens(n):
    """Count the n-queens solutions by trying every permutation of columns."""
    return sum(
        all(abs(p[i] - p[j]) != j - i for i in range(n) for j in range(i + 1, n))
        for p in permutations(range(n))
    )


def least_fixpoint(edges):
    """Return reach as the least fixpoint of the immediate-consequence operator."""
    reach = set()
    while True:
        new = set(edges) | {(x, y) for x, z in reach for w, y in edges if z == w}
        if new <= reach:
            return reach
        reach |= new


# Exercise 1
check("1 answer sets", count("assign.lp"), 6)
check("1 ground constraint instances",
      sum(line.startswith(":-") for line in ground_text("assign.lp")), 18)
check("1 without the constraint", count("assign_unconstrained.lp"), 3 ** 3)
check("1 fourth talk", answer_sets("assign.lp", "assign_fourth_talk.lp")[0], "UNSATISFIABLE")

# Exercise 2
sets = lambda *files: set(answer_sets(*files)[1])
check("2a", sets("negation_a.lp"), {frozenset("p"), frozenset("q")})
check("2b", sets("negation_b.lp"), set())
check("2c", sets("negation_c.lp"), {frozenset("p")})
check("2d", sets("negation_d.lp"), {frozenset("ab")})
check("2d with c", sets("negation_d.lp", "negation_d_fact.lp"), {frozenset("ac")})
check("2.1 tweety", sets("tweety.lp"), {frozenset({"flies(tweety)"})})
check("2.1 tweety a penguin", sets("tweety.lp", "tweety_penguin.lp"), {frozenset()})
refused = subprocess.run(["clingo", "safety_unsafe.lp"], cwd=HERE, capture_output=True, text=True)
check("2.2 unsafe is refused", "unsafe" in refused.stderr, True)
check("2.2 ground rules left", [l for l in ground_text("safety_fixed.lp") if l.startswith("bad")], ["bad(4)."])

# Exercise 3
E = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 5)]
N6 = [(1, 6), (2, 6), (3, 6)]
check("3 base", count("colouring.lp"), colourings(5, E, 3))
check("3 base is 12", colourings(5, E, 3), 12)
check("3 edge 3-5", count("colouring.lp", "colouring_edge.lp"), colourings(5, E + [(3, 5)], 3))
check("3 edge 3-5 is 6", colourings(5, E + [(3, 5)], 3), 6)
check("3 node 6", count("colouring.lp", "colouring_node6.lp"), colourings(6, E + N6, 3))
check("3 node 6 is 0", colourings(6, E + N6, 3), 0)
check("3 node 6, four colours",
      count("colouring.lp", "colouring_node6.lp", "colouring_fourth_colour.lp"), colourings(6, E + N6, 4))
check("3 node 6, four colours is 144", colourings(6, E + N6, 4), 144)
check("3 candidates before the test", 3 ** 5, 243)

# Exercise 4
for drop, expected in ((0, 18), (1, 432), (2, 480), (3, 36)):
    check(f"4.1 drop={drop}", count("scheduling.lp", "-c", f"drop={drop}"), expected)
    check(f"4.1 drop={drop}, brute force", sum(1 for _ in schedules(drop)), expected)
check("4.1 sixth talk", answer_sets("scheduling.lp", "scheduling_sixth_talk.lp")[0], "UNSATISFIABLE")
for drop, expected in ((1, "UNSATISFIABLE"), (2, "SATISFIABLE"), (3, "UNSATISFIABLE")):
    check(f"4.1 sixth talk, drop={drop}",
          answer_sets("scheduling.lp", "scheduling_sixth_talk.lp", models=1, extra=("-c", f"drop={drop}"))[0],
          expected)

PREFERS = dict(t4=1, t3=1, t1=3)
away = lambda at: sum(at[t][1] != s for t, s in PREFERS.items())
ann = lambda at: at["t1"][1] + at["t2"][1]
costs = [away(at) for at in schedules()]
report = clingo("scheduling.lp", "scheduling_preferences.lp", "0", "--opt-mode=optN", "-q")
check("4.2 optimum", report["Models"]["Costs"], [min(costs)])
check("4.2 optimal answer sets", report["Models"]["Optimal"], costs.count(min(costs)))
check("4.2 values", (min(costs), costs.count(min(costs))), (1, 6))
ranked = [(ann(at), away(at)) for at in schedules()]
report = clingo("scheduling.lp", "scheduling_priorities.lp", "0", "--opt-mode=optN", "-q")
check("4.3 optimum", report["Models"]["Costs"], list(min(ranked)))
check("4.3 optimal answer sets", report["Models"]["Optimal"], ranked.count(min(ranked)))
check("4.3 values", (min(ranked), ranked.count(min(ranked))), ((3, 2), 3))

# Exercise 5
EDGES = [("a", "b"), ("b", "c"), ("c", "a"), ("c", "d")]
result, found = answer_sets("reachability.lp")
check("5 answer sets", len(found), 1)
check("5 the answer set is the least fixpoint",
      found[0], frozenset(f"reach({x},{y})" for x, y in least_fixpoint(EDGES)))
check("5 reach pairs", len(found[0]), 12)
result, found = answer_sets("reachability.lp", "reachability_negation.lp")
unreach = {a for a in found[0] if a.startswith("unreach")}
check("5 with not, answer sets", len(found), 1)
check("5 with not, unreach", unreach, {f"unreach(d,{y})" for y in "abcd"})

# Exercise 6
for n, expected in ((4, 2), (5, 10), (6, 4), (7, 40), (8, 92)):
    check(f"6.1 n={n}, brute force", queens(n), expected)
    check(f"6.1 n={n}, pairwise", count("queens.lp", "-c", f"n={n}"), expected)
    check(f"6.3 n={n}, cardinality", count("queens_cardinality.lp", "-c", f"n={n}"), expected)

print("\nn   encoding      atoms  rules  ground lines  seconds")
for n in (8, 12, 16, 20):
    for name in ("queens.lp", "queens_cardinality.lp"):
        stats = clingo(name, "-c", f"n={n}", "--stats", "-q")
        lp = stats["Stats"]["LP"]
        print(f"{n:<3} {name[:-3]:<18} {lp['Atoms']:>6} {lp['Rules']['Final']:>6} "
              f"{len(ground_text(name, extra=('-c', f'n={n}'))):>8} {stats['Time']['Total']:>10.3f}")

print(f"\n{len(failures)} failure(s)" + (": " + ", ".join(failures) if failures else ""))
sys.exit(bool(failures))
