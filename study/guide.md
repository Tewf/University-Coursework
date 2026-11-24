# Alpes Advisor, read once: what it is, how to run it, how to extend it

Read top to bottom, once. Every result below was run on the **small** instance.
All commands run from `solution/alpes-advisor/`, after:

```bash
cd ~/Desktop/Etude/University-Coursework/Master/M1/S7/Logic/Project/solution/alpes-advisor
conda activate m1ai          # gives clingo and python; swipl is the system one
```

## 1. The project in 30 seconds

One knowledge base about the French Alps, written as facts. The same questions are
answered four times, with four kinds of logic, to compare them:

| Part | File you edit | Tool | In one line |
|---|---|---|---|
| 1 First-order logic | `fol/axioms.md` | paper | write rules as formulas; check them against the data |
| 2 Resolution | `resolution/resolution.py` | python | a proof engine; correct but explodes in size |
| 3 Prolog | `prolog/rules.pl` | swipl | ask questions of facts + rules; one answer per proof |
| 4 ASP | `asp/stay.lp`, `default.lp`, `quality.lp` (`params.lp` = settings) | clingo | find the best combination; possible vs certain |

The 20-minute extension is "add something to one of these files". Most likely
`rules.pl` or `stay.lp`. Section 6 has a recipe for each kind.

## 2. The data

A chain of `located_in` facts, plus side facts:

```
summit ──located_in──▶ commune ──▶ department ──▶ region
  │                      ▲
  └─in_massif─▶ massif   └── resort ──located_in── (a resort sits in a commune)
altitude(X, metres)   neighbour(commune, commune)   label(X, 'Readable name')
```

Type facts: `commune(C)`, `department(D)`, `region(R)`, `summit(S)`, `resort(R)`, `massif(M)`.
Two instances: `data/small/` (32 entities; 28 without the 4 massifs, the n of the notebook) and `data/medium/` (about 500). Each has
`facts.pl` (Prolog), `facts.lp` (ASP) and CSV copies.

**Small, the whole of it:**

| Summit | Communes | Massif | Alt. |
|---|---|---|---|
| aiguille_croche | hauteluce, les_contamines_montjoie, megeve, saint_gervais_les_bains | beaufortain | **2472 and 2487** |
| arete_de_tricot | saint_gervais_les_bains | mont_blanc | 3221 |
| chard_du_beurre | hauteluce | beaufortain | 1893 |
| montagne_d_anterne | passy | giffre | 2000 |
| montagne_d_outray | hauteluce | beaufortain | 2346 |
| plateau_des_saix | **none** | faucigny | 1639 |
| signal_de_bisanne | **none** | beaufortain | 1941 |
| tete_de_la_cicle | hauteluce, les_contamines_montjoie | beaufortain | 2552 |

| Resort | Commune | Alt. |
|---|---|---|
| flaine | passy | 1600 |
| les_saisies | hauteluce | 1650 |
| plaine_joux | passy | 1360 |
| saint_nicolas_de_veroce | saint_gervais_les_bains | **none** |
| domaine_de_praz_sur_arly | praz_sur_arly | **none** |

12 communes; `hauteluce` and `la_giettaz` are in `savoie`, `les_houches` in **no
department**, the 9 others in `haute_savoie`; both departments are in `auvergne_rhone_alpes`.

**The anomalies (in bold above), never fixed, only detected:** two altitudes
(aiguille_croche), unknown altitude (2 resorts), summit in no commune (2), commune
without department (les_houches), one-way neighbour (`neighbour(combloux, sallanches)`
exists, the reverse does not). Unknown altitude is **not** zero.

## 3. Running each part

```bash
# Prolog: interactive. Type a query at ?- , end it with a full stop.
swipl data/small/facts.pl prolog/rules.pl
#   ?- inside(flaine, X).          ;  = next answer    .  = stop
#   ?- findall(X, inside(flaine, X), L), length(L, N).    all answers at once
#   ?- [prolog/rules].             reload after editing (or: ?- make.)
#   ?- halt.                       quit;  Ctrl-C then a  = abort a loop

# ASP
clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN --project
clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN --project -c k=2
clingo data/small/facts.lp asp/params.lp asp/default.lp 0 --enum-mode=brave     # or cautious
clingo data/small/facts.lp asp/quality.lp

# Resolution
python resolution/kb.py data/small/facts.pl 10        # writes extract_10.txt
python resolution/resolution.py extract_10.txt prove "LocatedIn(aiguille_croche,auvergne_rhone_alpes)" unit
#   prove X : adds not-X, looks for a contradiction.   refute X : adds X.
#   strategies: naive | sos | unit
```

Reading clingo output: the answers after `OPTIMUM FOUND` are the optimal ones;
`Optimization : -7773` means 7773 (clingo minimises, so a maximum prints negative);
`Models` = answer sets found, `Optimal` = how many are optimal.

## 4. Reading Prolog

```prolog
located_in(flaine, passy).                 % a fact
inside(X, Y) :- located_in(X, Y).          % a rule: inside(X,Y) IF located_in(X,Y)
inside(X, Z) :- located_in(X, Y), inside(Y, Z).   % second rule = OR; comma = AND
```

- Capital letter or `_` = variable; lowercase = constant. Every clause ends with `.`
- A query is answered by trying clauses **top to bottom**, goals **left to right**,
  depth first. Each way of proving it is one answer, so the **same value can come
  several times**: `inside(aiguille_croche, X)` gives 12 answers, 7 distinct (4
  communes, each leading to the department and the region again).
- `\+ G` = "G cannot be proved" (negation as failure). Unknown counts as false.
- `X is A + 1` computes; `X = A + 1` only builds the term `A+1`.
- `(Cond -> Then ; Else)` = if-then-else. `X \== Y` = not the same term.
  `S1 @< S2` = alphabetical order (to keep each pair once).

**Collecting answers** (this is half the quiz and most extensions):

| Call | Gives | If nothing | Duplicates |
|---|---|---|---|
| `findall(X, G, L)` | the list of all X | `L = []` | kept |
| `setof(X, G, L)` | sorted list | **fails** | removed |
| `setof(X, V^G, L)` | same, V not grouped | fails | removed |
| `aggregate_all(count, G, N)` | the number of proofs | `N = 0` | counted |
| `aggregate_all(max(V, X), G, max(M, Who))` | max value and its holder | **fails** | — |
| `aggregate_all(min(V, X), G, min(M, Who))` | min value and its holder | **fails** | — |
| `aggregate_all(sum(V), G, S)` | sum | `S = 0` | counted |

`setof` with a variable in G that is not in X gives **one answer per value** of that
variable (grouping); `V^` stops it. Example: `high_resorts` uses `A^` so the
altitude does not split the list.

**What is in `rules.pl`** (each predicate has RUN / SMALL / KEY comments in the file):

| Predicate | Shape to reuse |
|---|---|
| `inside/2` | recursion: closure of located_in |
| `adjacent/2` | make a relation symmetric |
| `resort_massif/2` | join several facts; `distinct/2` drops repeats |
| `summits_in_department/2`, `high_resorts/2` | `setof`, with `-> ; L = []` to avoid failing |
| `highest_summit/3` | `aggregate_all(max(V, X), …)` |
| `reaches/3`, `communes_within/3` | recursion bounded by N |
| `reachable_naive/2` vs `reachable/2` | loops forever vs `:- table` |
| `snowy/1`, `not_snowy/1` | a threshold; `\+` |
| `two_altitudes/1`, `asymmetric_neighbour/2`, `commune_without_department/1` | detect an anomaly |

## 5. Reading ASP

```
a :- b, not c.                    a is true if b is, and c is NOT (default negation)
{ stay(R) : resort(R) } = k.      choose exactly k resorts (a choice rule)
1 { step(R,M) : resort_massif(R,M) } 1 :- stay(R).   each chosen resort: exactly one massif
:- step(R1,M), step(R2,M), R1 != R2.     a constraint: forbid this (two steps, same massif)
#maximize { A, R : stay(R), … }.  optimise the sum of A over the distinct (A, R)
#show stay/1.                     print only stay/1
```

An **answer set** is one complete world that respects every rule. `stay.lp` is the
classic pattern: **generate** (choice rule) → **test** (constraints remove bad worlds)
→ **optimise**. Every variable must appear in a positive atom of the body (`resort(R)`,
`commune(C)`…), or clingo says *unsafe variables*.

`stay.lp` on small: k=2 → 5773, `{les_saisies, saint_nicolas_de_veroce}`;
k=3 → 7773, two stays (the same + `plaine_joux` or + `flaine`, both in Passy);
k=1 → 3221; k=4 → UNSATISFIABLE (only 3 massifs reachable).
`default.lp`: brave (true in some world) = flaine, les_saisies + the 2 unknown;
cautious (true in all) = flaine, les_saisies.

## 6. The extension: protocol and recipes

**Protocol (20 min):**
1. Read the request twice; find the closest recipe below (2 min).
2. Add the code **at the end** of the file named (Prolog: `rules.pl`; stay: `stay.lp`;
   anomalies: `quality.lp`; resolution: `resolution.py`). Keep the existing code intact.
3. Reload and test on **small** at once; check the answer by hand with the tables of §2.
4. Add one comment line above it: what it does and how to call it.
5. Run `../../check.sh` at the end if there is time (from the Project folder: `./check.sh`).

### Prolog recipes (add to `prolog/rules.pl`, test with `?- [prolog/rules].` then the query)

```prolog
% A list, sorted, no repeats, grouped by M  ->  one answer per massif
summits_in_massif(M, L) :- massif(M), setof(S, in_massif(S, M), L).
%   ?- summits_in_massif(massif_du_giffre, L).   L = [montagne_d_anterne]

% A count (0 when nothing: never fails)
resorts_in_department(D, N) :- department(D), aggregate_all(count, (resort(R), inside(R, D)), N).
%   haute_savoie 4, savoie 1

% A count per group, keeping only non-zero
resorts_per_commune(C, N) :- commune(C), aggregate_all(count, (resort(R), located_in(R, C)), N), N > 0.
%   hauteluce-1, passy-2, praz_sur_arly-1, saint_gervais_les_bains-1

% A minimum (or max) with its holder
lowest_known_summit(S, A) :- aggregate_all(min(V, X), (summit(X), altitude(X, V)), min(A, S)).
%   plateau_des_saix 1639

% Pairs, each once
same_massif(S1, S2) :- in_massif(S1, M), in_massif(S2, M), S1 @< S2.
%   10 pairs (all in beaufortain: 5 summits -> 5*4/2)

% "Has no ...": negation as failure
communes_without_summit(C) :- commune(C), \+ (summit(S), located_in(S, C)).
%   7: combloux, demi_quartier, domancy, la_giettaz, les_houches, praz_sur_arly, sallanches

% "X or Y" in the body: ( A ; B )
unknown_altitude_entity(X) :- (summit(X) ; resort(X)), \+ altitude(X, _).
%   [domaine_de_praz_sur_arly, saint_nicolas_de_veroce]

% Reuse the closure, then filter by type
region_of(X, R) :- inside(X, R), region(R).

% Shortest number of steps between two communes (first N that works)
distance(A, B, N) :- between(1, 20, N), reaches(A, B, N), !.
%   ?- distance(les_houches, la_giettaz, N).   N = 3

% A path without cycles, as a list (visited list = no loop)
path(A, B, P) :- path_(A, B, [A], Q), reverse(Q, P).
path_(B, B, V, V).
path_(A, B, V, P) :- adjacent(A, C), \+ memberchk(C, V), path_(C, B, [C|V], P).

% All groups at once: a list of Key-List pairs
summits_by_massif(L) :- findall(M-Ss, setof(S, in_massif(S, M), Ss), L).
```

New predicate that recurses over a cycle (adjacent)? Add `:- table name/2.` above it,
or a depth bound N, or a visited list. Otherwise it loops.

### ASP recipes (add to `asp/stay.lp`, run the stay command of §3)

```
% Forbid a resort / require a resort
:- stay(flaine).
:- not stay(les_saisies).

% A minimum altitude per step (a constant you can change with -c min_alt=…)
#const min_alt=0.
:- stay(R), resort_commune(R, C), best(C, A), A < min_alt.
:- stay(R), resort_commune(R, C), not known_summit(C), min_alt > 0.
%   -c min_alt=2400: k=3 UNSATISFIABLE; k=2 -> 5773 (les_saisies, saint_nicolas)

% At least one step in Savoie (a count in a constraint)
in_savoie(R) :- resort_commune(R, C), located_in(C, savoie).
:- #count { R : stay(R), in_savoie(R) } < 1.
%   k=3: still 7773, 2 stays (les_saisies is in Savoie)

% At most 2 steps per department
dept(R, D) :- resort_commune(R, C), located_in(C, D), department(D).
:- department(D), #count { R : stay(R), dept(R, D) } > 2.

% A second criterion. W@L: L is the priority level, the HIGHER level is optimised first.
% The existing #maximize has no @, so it is level 0. Level -1 = only breaks ties:
known_alt_resort(R) :- resort(R), altitude(R, _).
#minimize { 1@-1, R : stay(R), not known_alt_resort(R) }.
%   prints "Optimization: -7773 1" (level 0 first, then level -1); still 2 stays (tie)
%   With 1@1 instead it would become the MAIN criterion: "1 -7773".
```

New anomaly (add to `asp/quality.lp`, run `clingo data/small/facts.lp asp/quality.lp`):

```
has_altitude(R) :- resort(R), altitude(R, _).
inconsistency(resort_without_altitude, R) :- resort(R), not has_altitude(R).
n_issues(N) :- N = #count { K, X : inconsistency(K, X) ; K, A, B : inconsistency(K, A, B) }.
#show n_issues/1.
%   n_issues(5) and the 2 new inconsistencies
```

The same anomaly in Prolog (`rules.pl`): `resort_without_altitude(R) :- resort(R), \+ altitude(R, _).`

### Resolution recipe (a new strategy in `resolution/resolution.py`)

Three edits inside `prove`:

```python
if strategy not in ("naive", "sos", "unit", "input"):     # 1. accept the name
...
goal = [frozenset(c) for c in goal]
initial = set(kb) | set(goal)                             # 2. remember the input clauses
...
            if strategy == "unit" and len(given) != 1 and len(other) != 1:
                continue
            if strategy == "input" and given not in initial and other not in initial:
                continue                                  # 3. one parent must be an input clause
```

Run: `python resolution/resolution.py extract_10.txt prove "LocatedIn(aiguille_croche,auvergne_rhone_alpes)" input`
Result on n=10: hits the cap (100 000) on all three goals: it is naive with one
restriction, still exploding. Any strategy = one `if … continue` in that loop.

### When it breaks

| Message | Cause | Fix |
|---|---|---|
| `Syntax error: … operator expected` | missing `.` or `,` | end every clause with `.` |
| `Unknown procedure: foo/2` | typo in a name, or wrong number of arguments | compare with the definition |
| `Singleton variables: [X]` (warning) | a variable used once: often a typo | rename it `_` or fix the spelling |
| `false.` where you expected a list | `setof`/`max` on nothing | use `findall`, or `( … -> … ; L = [] )` |
| the query never returns | a loop on a cycle | Ctrl-C, `a`; add `:- table`, a bound, or a visited list |
| clingo `unsafe variables in` | a variable only in `not …` or in the head | add a domain atom: `resort(R)`, `commune(C)` |
| clingo `info: atom does not occur in any rule head` | typo in a predicate name | check the spelling and arity |
| clingo `UNSATISFIABLE` | constraints too strong (or k too big) | test with a smaller k, remove one constraint |
