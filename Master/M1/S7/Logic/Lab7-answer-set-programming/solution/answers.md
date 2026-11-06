# Lab 7: written answers

Every number below is rerun by `check_answers.py`, which also recomputes the countable
ones by brute force, without clingo. Run with clingo 5.8.2, in the `m1ai` environment.

## Exercise 1: rooms and talks (`assign.lp`)

- **Answer sets**: 6, read on the `Models` line. They are the 3! ways to give the three rooms to the three talks.
- **`--text`**: the facts, one `#count` cardinality per talk for the choice rule, and the ground constraint. It has 18 instances: 3 rooms times 6 ordered pairs of distinct talks. Each clash is written twice because `T1 != T2` holds in both orders; `T1 < T2` would keep 9.
- **Without the constraint**: 27 answer sets, 3^3, since each talk picks a room freely.
- **With a fourth talk**: `UNSATISFIABLE`. Four talks cannot take distinct rooms among three, so the instance has no solution; the encoding is not at fault.

## Exercise 2: default negation and stable models

| Program | Answer sets | Why |
|---|---|---|
| (a) | $\{p\}$, $\{q\}$ | each atom blocks the other's rule; $\varnothing$ derives too much, $\{p,q\}$ too little |
| (b) | none | see below |
| (c) | $\{p\}$ | nothing derives $q$, so the rule survives |
| (d) | $\{a, b\}$ | nothing derives $c$, so the rule fires |

- **(d) with `c.`**: the answer set becomes $\{a, c\}$ and $b$ disappears. Adding a fact withdrew a conclusion, so **monotonicity** is lost: classically, $KB \models \alpha$ implies $KB \cup \{\beta\} \models \alpha$.
- **Why (b) has none**: only two candidates exist. Under $\varnothing$ the rule survives the reduct and derives $p$, more than the candidate. Under $\{p\}$ the rule is deleted and nothing derives $p$, less than the candidate. Neither reproduces itself.
- **Prolog on `p :- \+ p.`**: proving `p` needs `\+ p`, which needs a proof of `p`, and so on. No proof ends and no failure is ever finite, so there is no verdict. SWI-Prolog 9.0.4 stops with a stack resource error. ASP gives a verdict because it tests candidates instead of searching for a proof.

### 2.1 Tweety (`tweety.lp`)

`flies(X) :- bird(X), not penguin(X).` gives `flies(tweety)`; after `penguin(tweety).` it gives nothing, and the program still has one, empty, shown answer set.

- **Same as Lab 6**: the same conclusions, and the same retraction when the fact is added.
- **Different**: Prolog reaches its verdict by running a goal, when the search for `penguin(tweety)` fails. Clingo has no goal: with `penguin(tweety)` in the candidate, the reduct deletes the ground rule for `flies(tweety)`, so nothing derives it.

### 2.2 Safety (`safety_unsafe.lp`, `safety_fixed.lp`)

- **Unsafe variable**: `X`. It occurs only under `not`, so no positive atom says which constants to try, and the grounder cannot start.
- **Fix**: the domain predicate `value(1..4).`, then `bad(X) :- value(X), not p(X).`
- **Ground rules left**: only `bad(4).`, as a fact. For 1, 2 and 3, `p` is a fact, so `not p` is false and the rule goes; for 4, `p(4)` can never hold, so `not p(4)` is true and leaves the body.

## Exercise 3: graph colouring (`colouring.lp`)

1. **The program**: `1 { col(N,C) : color(C) } 1 :- node(N).` and `:- edge(X,Y), col(X,C), col(Y,C).`
2. **Count**: 12. The triangle 1-2-3 takes 3! = 6 colourings. Triangle 2-3-4 then forces node 4 to node 1's colour, and node 5 has 2 choices.
3. **With `edge(3,5)`**: 6. Node 5 must now avoid the distinct colours of 3 and 4, which leaves one.
4. **With node 6**: `UNSATISFIABLE`, because nodes 1, 2, 3 and 6 form a clique of four and three colours cannot do it. With a fourth colour: 144, that is 4! = 24 for the clique, times 2 for node 4, times 3 for node 5.
5. **One-way edges**: enough. The constraint asks only that both ends share `C`, which reads the same from either end, so each edge is tested once and the direction plays no part.

**Reflection.** The choice rule generates, the constraint tests. That makes 3^5 = 243 candidates before testing, of which 12 survive. A depth-first Prolog program would colour one node at a time and backtrack on a clash, so what it explores depends on the node order and on where the test sits. Clingo states no such order, and its solver does not list the 243 either: it propagates and learns from conflicts.

## Exercise 4: scheduling (`scheduling.lp`)

### 4.1 Hard constraints

**18 answer sets.** Talks t1, t3 and t4 have audiences above 40, so they all need r1, which makes 3! = 6 orders. For each, t2 and t5 go to r2 in 3 ways, avoiding their own speaker's slot and each other.

| Constraint removed | Answer sets |
|---|---|
| none | 18 |
| one talk per room and slot | 432 |
| audience within capacity | 480 |
| one talk per speaker and slot | 36 |

**With t6**: `UNSATISFIABLE`. To find the cause, relax one constraint at a time and look for the run that becomes satisfiable. Here only removing the capacity constraint does (`-c drop=2`): an audience of 200 fits neither room, 150 or 40.

### 4.2 Preferences (`scheduling_preferences.lp`)

`#minimize { 1,T : prefers(T,P), at(T,_,S), S != P }.`

- **Why several answer sets with falling costs**: clingo prints each model it finds, then searches for a strictly cheaper one. This run printed costs 3, then 1, then `OPTIMUM FOUND`.
- **With `--opt-mode=optN`**: 6 optimal answer sets, of cost 1. t3 and t4 share r1, so they cannot both have slot 1: one of them is always away. Placing t1 at slot 3 then gives 2 orders times 3 placements of t2 and t5.

### 4.3 Priorities (`scheduling_priorities.lp`)

- **What changes**: the optimum is now 3 at level 2 and 2 at level 1, reached by 3 answer sets. Ann's two talks take slots 1 and 2, the smallest possible sum since one speaker needs two slots. So t1 loses its preferred slot 3, and level 1 rises from 1 to 2.
- **How two answer sets compare**: level by level from the highest, as on a dictionary. A lower level decides only between answer sets that tie on every higher level.

## Exercise 5: ASP against Datalog (`reachability.lp`)

1. **One answer set**, with 12 `reach` atoms: a, b and c each reach all four nodes, d reaches none. With no `not` and no choice, it is the least Herbrand model, which is the least fixpoint of $T_P$. The checker recomputes that fixpoint directly and gets the same set.
2. **The cycle**: grounding works bottom-up over a finite set of atoms, here 16 possible `reach` atoms, and an atom already derived adds nothing, so the fixpoint is reached. Untabled Prolog works top-down and depth-first, and the recursive rule never runs out of derivations on a cycle: with the base clause first it prints b, c, a, d and then the same answers again, forever.
3. **With `unreach/2`**: still one answer set, adding `unreach(d,a)`, `unreach(d,b)`, `unreach(d,c)`, `unreach(d,d)`. `reach` does not depend on `unreach`, so `reach` is complete before `not reach` is read.
4. **Against program (a)**: there, `p` and `q` depend on each other through `not`, a cycle through negation, which is what opens two alternatives. Here no such cycle exists: the program is **stratified**.
5. **The fragment**: Datalog with stratified negation, which has a unique model.

## Exercise 6: what grounding N-Queens costs

### 6.1 Counting (`queens.lp`)

| n | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| Answer sets | 2 | 10 | 4 | 40 | 92 |

### 6.2 and 6.3 Measuring both encodings (`queens.lp`, `queens_cardinality.lp`)

Stopping at the first answer set. "Ground lines" counts the lines of `--text`. Times are from one run on one machine, too small to compare closely.

| n | Encoding | Atoms | Rules | Ground lines | Seconds |
|---|---|---:|---:|---:|---:|
| 8 | pairwise | 96 | 608 | 521 | 0.001 |
| 8 | cardinality | 210 | 466 | 93 | 0.002 |
| 12 | pairwise | 192 | 2008 | 1829 | 0.004 |
| 12 | cardinality | 370 | 746 | 141 | 0.002 |
| 16 | pairwise | 320 | 4736 | 4433 | 0.011 |
| 16 | cardinality | 562 | 1090 | 189 | 0.003 |
| 20 | pairwise | 480 | 9240 | 8781 | 0.027 |
| 20 | cardinality | 786 | 1498 | 237 | 0.005 |

- **How the size evolves**: from n = 8 to n = 20, n grows by 2.5 and the pairwise ground program by about 17, close to 2.5^3: it writes one constraint per pair of squares in a line, roughly $n^3$ of them. The cardinality one has one rule per row, column and diagonal, $6n - 2$ rules printed on $12n - 3$ lines, so its lines grow by 2.5. But each of those rules holds more atoms as n grows, so a line is not a fixed unit: its bytes grow by 5.6, and its solver rules by 3.2. It also has more atoms, because clingo adds auxiliary ones for the cardinalities.
- **Termination**: grounding terminates in both. There are no function symbols, and `n` fixes finitely many constants.
- **"Finite does not mean cheap"**: both encodings give the same counts for n = 4 to 8, and both terminate, yet at n = 20 the pairwise ground program is larger in every unit: 37 times in lines (8781 against 237), 6.2 times in solver rules, 5.1 times in bytes. Termination says nothing about size, and the size depends on how the same problem is written. At these n the cost shows in the size, not yet in the time.
