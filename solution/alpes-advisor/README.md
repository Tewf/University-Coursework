# Alpes Advisor

A small assistant for Alpine geography, built four ways. The facts are summits, massifs,
communes, departments, one region and ski resorts. The same knowledge is reasoned over
in four formalisms: first-order logic, resolution over propositional clauses, Prolog,
and ASP (answer set programming). The data is incomplete on purpose, so every part must cope with gaps and
contradictions instead of repairing them.

## The data

Two instances, in `data/small/` (32 entities, used for hand proofs and for resolution)
and `data/medium/` (521 entities, used for Prolog and ASP). Each holds the same facts in
three forms: `facts.pl` (Prolog), `facts.lp` (clingo) and CSV files.

| Fact | What it records |
|---|---|
| `commune/1 department/1 region/1 summit/1 resort/1 massif/1` | the type of an entity |
| `label/2` | the name as printed, accents included: `label(les_contamines_montjoie, …)` |
| `located_in/2` | the hierarchy: summit or resort, then commune, then department, then region |
| `in_massif/2` | the massif of a summit |
| `neighbour/2` | communes that border each other, as recorded |
| `altitude/2` | metres; an entity may have several facts, or none |

Reading rules: no altitude fact means the altitude is **unknown, not zero**; one summit may straddle several communes; a `neighbour/2` fact may lack its reverse.

Deliberate anomalies (found by the checks of parts 3 and 4): a summit with two altitudes
(`aiguille_croche`: 2472 and 2487), a commune with no department (`les_houches`),
asymmetric neighbour facts (`combloux` lists `sallanches` but not the reverse), summits
with no commune, and resorts with no altitude.

## The four parts

1. **First-order logic** (`fol/axioms.md`): axioms for transitivity of `LocatedIn`,
   symmetry of `Neighbour`, at most one department per commune and at least one commune
   per summit; four sentences (E1-E4) formalised and checked on small; a proof that
   {transitivity, irreflexivity, seriality} has only infinite models.
2. **Resolution** (`resolution/`): clausal forms and unifications by hand
   (`hand-proofs.pdf`, text in `hand-proofs.md`), then `resolution.py`, a propositional
   refutation prover with three strategies (naive, set of support `sos`, unit) measured on
   `kb.py` extracts of n = 10, 12, 14 entities.
3. **Prolog** (`prolog/rules.pl`): closures, `setof`/`aggregate_all`, bounded and tabled
   reachability, negation as failure, detection of missing or inconsistent data.
4. **ASP** (`asp/`): a stay of `k` resorts maximising altitude (`stay.lp`), a default
   rule with exceptions (`default.lp`), data-quality atoms (`quality.lp`);
   `params.lp` holds the threshold and `k`.

`notebook/notebook.md` (and `notebook.pdf`) is a one-page record of every numerical answer.

## Layout

```
data/small/ data/medium/   facts.pl, facts.lp, CSV (never edited)
fol/axioms.md              part 1
resolution/kb.py           propositional extract of n entities (provided code)
resolution/resolution.py   part 2: resolve(), prove(), three strategies
resolution/hand-proofs.*   part 2 by hand
prolog/rules.pl            part 3
asp/params.lp stay.lp default.lp quality.lp   part 4
notebook/notebook.md       results, with question ids
```

## Requirements

Python 3.10+, SWI-Prolog 9+, clingo 5.5+ (`pip install clingo` if there is no `clingo`
command; then use `python -m clingo`). Run everything from this folder.

## Running each part

```bash
# Part 1: no program; the Prolog queries that check each formula are in fol/axioms.md

# Part 2: write a 10-entity extract, then prove or refute a goal
python resolution/kb.py data/small/facts.pl 10          # writes extract_10.txt here
python resolution/resolution.py extract_10.txt prove  "LocatedIn(aiguille_croche,auvergne_rhone_alpes)" sos
python resolution/resolution.py extract_10.txt refute "LocatedIn(megeve,savoie)" unit
python resolution/resolution.py extract_10.txt prove  "LocatedIn(les_houches,haute_savoie)" unit
#   strategies: naive | sos | unit; output: found or not, and resolvents generated

# Part 3: interactive session, then queries such as ?- inside(aiguille_croche, X).
swipl data/small/facts.pl prolog/rules.pl               # data/medium/ for the large one
swipl -q -g halt data/small/facts.pl prolog/rules.pl   # load check: silent, exit 0

# Part 4: stay (k=3 by default; -c k=2 overrides), default rule, data quality
clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN --project
clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave
clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=cautious
clingo data/small/facts.lp asp/quality.lp
```

## Where to add what

Start from what the task asks, follow one branch, add the code **at the end** of the
file named, then run the test line of that branch on small.

```
What does the task ask for?
│
├─ A new question about the data ............................ prolog/rules.pl
│   ├─ a list, sorted, no repeats ........ setof(X, Goal, L)          (fails if empty)
│   ├─ a list that may be empty ........... findall(X, Goal, L)
│   ├─ "how many" ......................... aggregate_all(count, Goal, N)
│   ├─ highest / lowest + who ............. aggregate_all(max(V, X), Goal, max(M, Who))
│   ├─ "has no …", "missing …" ............ \+ Goal          (negation as failure)
│   ├─ "anywhere above / inside" .......... reuse inside/2   (closure of located_in)
│   └─ along neighbours (paths, steps) .... reuse adjacent/2, reaches/3; a new recursion
│                                           needs :- table, a bound N, or a visited list
│   test:  swipl data/small/facts.pl prolog/rules.pl   then  ?- your_predicate(…).
│
├─ Change the stay (forbid, require, a minimum, a limit) ....... asp/stay.lp
│   ├─ forbid / require a resort .......... :- stay(r).      :- not stay(r).
│   ├─ a condition every step must meet ... :- stay(R), <condition broken by R>.
│   ├─ at least / at most n of a kind ..... :- #count { R : stay(R), kind(R) } < n.
│   └─ a second thing to optimise ......... #minimize { W@-1, R : … }.   (-1 = tie-break)
│   test:  clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN --project
│
├─ Change a setting (k, the snow threshold) .................... asp/params.lp
│   (or without editing:  -c k=2  on the clingo command line)
│
├─ Snow, exceptions, "possible" vs "certain" ................... asp/default.lp
│   test:  clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave
│          (then cautious)
│
├─ Detect a new anomaly in the data .... asp/quality.lp  and/or  prolog/rules.pl
│   ├─ ASP:    inconsistency(new_kind, X) :- domain(X), not has_thing(X).
│   └─ Prolog: new_kind(X) :- domain(X), \+ thing(X, _).
│   test:  clingo data/small/facts.lp asp/quality.lp
│
├─ A new resolution strategy, or a different goal ......... resolution/resolution.py
│   ├─ strategy: add its name to the check at the top of prove(), then one
│   │            "if strategy == 'name' and <pair not allowed>: continue" in the loop
│   └─ goal only: no code; change the atom on the command line
│   test:  python resolution/kb.py data/small/facts.pl 10
│          python resolution/resolution.py extract_10.txt prove "<Atom>" <strategy>
│
└─ A new formula / axiom ........................................ fol/axioms.md
    write it (∀ with →, ∃ with ∧), then check it on the data with a Prolog query
    that searches for a counterexample (the table in that file shows how)
```

Every branch: change one thing, test at once, compare with the data by hand.

Where the results are: each predicate in `prolog/rules.pl` and each `.lp` file carries
its run command and its output on small (`RUN`, `SMALL`, `RESULTS` comments; `KEY` marks
the point to remember); the resolution measurements are the `RESULTS` table in
`resolution/resolution.py`; everything is gathered in `notebook/notebook.md`.

## Question ids

References such as "(Q3.2)" in the files and the notebook point to these questions.

| Id | What it asks |
|---|---|
| Q1.1 | which of axioms (a)-(d) and sentences (E1)-(E4) the small instance satisfies |
| Q1.2 | one false formula and the exact fact that refutes it |
| Q2.1 | clausal forms of (E2) and axiom (c), by hand |
| Q2.2 | whether each of two pairs of terms unifies, and the substitution if so |
| Q2.3 | resolvents generated per strategy, goal kind and n (10, 12, 14) |
| Q2.4 | which strategy is best, on what, and what happens for the unprovable goal |
| Q2.5 | how the count of starting clauses grows with n; extrapolation to small and medium |
| Q3.1 | results of `summits_in_department` and `high_resorts` (1500, 2000) |
| Q3.2 | findall vs setof vs count on `commune_without_resort_near_resort`; setof with no solution; `highest_summit` |
| Q3.3 | `communes_within` at 1, 2, 3 steps; does `reachable_naive` terminate; tabled and bounded versions |
| Q3.4 | how many resorts `not_snowy` returns, how many have no altitude, effect of adding a fact |
| Q3.5 | inconsistencies found; `summit_without_massif`; why its answer is debatable |
| Q3.6 | complete Q1.1 by querying Prolog |
| Q4.1 | optimum and distinct optimal stays for k = 2, 3; why more answer sets than stays without `#project` |
| Q4.2 | the sign of the optimum clingo prints |
| Q4.3 | optimal stays on medium without the distinct-communes constraint |
| Q4.4 | time and optimal stays for k = 3 on medium; comparison with resolution |
| Q4.5 | brave and cautious `snowy/1`; effect of an `exception/1` |
| Q4.6 | inconsistencies found in ASP, compared with Prolog |
