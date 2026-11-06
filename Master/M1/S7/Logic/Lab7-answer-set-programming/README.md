# Lab7: Answer Set Programming

Lecture 6's third paradigm run for real in clingo: the rooms-and-talks program
counted and grounded, default negation and stable models predicted on paper then
checked, graph colouring as generate and test, scheduling with `#minimize` and
priority levels, reachability compared with Datalog and Prolog, and N-Queens to
measure what grounding costs.

## State

Done: all six exercises, as clingo programs under `solution/`, with the written
answers in `solution/answers.md`. `solution/check_answers.py` reruns every number
and recomputes the countable ones by brute force without clingo: 60 checks, all
passing, on clingo 5.8.2. The rooms program has 6 answer sets, the graph 12
colourings, the schedule 18 timetables, with an optimum of cost 1 reached by 6 of
them; the sixth talk is impossible because of the capacity constraint alone.
N-Queens gives 2, 10, 4, 40 and 92 for n = 4 to 8; from n = 8 to 20 the pairwise
ground program grows from 521 lines to 8781, the cardinality one from 93 to 237.

## Layout

- `solution/assign*.lp`: exercise 1.
- `solution/negation_*.lp`, `tweety*.lp`, `safety_*.lp`: exercise 2.
- `solution/colouring*.lp`: exercise 3.
- `solution/scheduling*.lp`: exercise 4; `-c drop=1`, `2` or `3` switches one
  constraint off.
- `solution/reachability*.lp`: exercise 5.
- `solution/queens*.lp`: exercise 6, the two encodings.
- `solution/answers.md`: the written answers.
- `solution/check_answers.py`: reruns and checks them.

## What the handout provides

A seven-page PDF and its text extraction: installing clingo or using the online
environment, a table of commands, a syntax reminder, then six exercises with
their programs and `TODO` lines. The programs are printed in the PDF; no starter
`.lp` files are linked from the course site, so they were typed from it.

| Exercise | Asks |
|---|---|
| 1 | Count the answer sets of the rooms-and-talks program, read its ground form, remove the constraint, add a fourth talk |
| 2 | Predict the answer sets of four small programs; Tweety in ASP against Prolog; fix an unsafe rule with a domain predicate |
| 3 | Colour a five-node graph with three colours, then predict what added edges, a node and a fourth colour change |
| 4 | Place five talks in two rooms over three slots, then optimise preferences with `#minimize` and priority levels |
| 5 | Reachability on a cyclic graph: its unique answer set, the least fixpoint, and adding `not` |
| 6 | Count N-Queens solutions for n = 4 to 8, measure grounding at n = 8, 12, 16, 20, and compare two encodings |

## Running it

The `m1ai` environment declares clingo (5.8.2 there), so there is nothing to
install.

```bash
conda activate m1ai
cd solution
clingo assign.lp 0
clingo scheduling.lp scheduling_preferences.lp 0 --opt-mode=optN
python check_answers.py
```

## Where the explanation lives

This folder holds code. The concepts are in the Notes vault, under
`S7/Logic/Labs/Lab 7 - Answer Set Programming.md` for the lab, and the concept
notes `Answer Set Programming`, `Stable Model Semantics` and
`Gelfond-Lifschitz Reduct`.
