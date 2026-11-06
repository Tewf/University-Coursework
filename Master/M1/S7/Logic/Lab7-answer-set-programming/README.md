# Lab7: Answer Set Programming

Lecture 6's third paradigm run for real in clingo: the rooms-and-talks program
counted and grounded, default negation and stable models predicted on paper then
checked, graph colouring as generate and test, scheduling with `#minimize` and
priority levels, reachability compared with Datalog and Prolog, and N-Queens to
measure what grounding costs.

## State

Not started. The handout is filed; `solution/` does not exist yet.

## What the handout provides

A seven-page PDF and its text extraction: installing clingo or using the online
environment, a table of commands, a syntax reminder, then six exercises with
their programs and `TODO` lines. The programs are printed in the PDF; no starter
`.lp` files are linked from the course site.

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
clingo prog.lp 0     # enumerate every answer set
```

## Where the explanation lives

This folder holds code. The concepts are in the Notes vault, under
`S7/Logic/Labs/Lab 7 - Answer Set Programming.md` for the lab, and the concept
notes `Answer Set Programming`, `Stable Model Semantics` and
`Gelfond-Lifschitz Reduct`.
