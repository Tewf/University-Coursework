# Lab6: Prolog and Datalog

Lecture 6's three paradigms met in one interpreter: a family tree queried through
SLD-resolution and watched in the tracer, list predicates and a cyclic graph that
defeats depth-first search until a visited list bounds it, negation as failure
with the penguin that takes a conclusion back, and a left-recursive `ancestor/2`
that loops until tabling gives it Datalog's least-fixpoint semantics.

## State

Done: the four exercises and both bonus options, as four Prolog files under
`solution/`, every query of the handout run under SWI-Prolog 9.0.4. Ann's
grandchildren are cara and dan; bob's only sibling is beth; ann's descendants
come out as bob, beth, cara, evan, dan. `my_append(X, Y, [a, b])` gives the three
splits then stops. On the five-edge graph with its cycle, `path(a, X)` repeats
b, c, e, d, a without end (the first twelve answers cover the cycle twice), where
`reach(a, X)` gives b, c, e, d once each. `flies(tweety)` is true until
`penguin(tweety)` is added, then false; `\+ parent(ann, dan)` is true. The
left-recursive `ancestor(ann, X)` does not return within two seconds untabled
and returns five answers tabled; materialised, `ancestor/2` holds nine pairs and
`descendant/2` the same nine reversed; dan and evan are childless.

The explained Quarto book in `solution-explained/` solves the five exercises again
chapter by chapter, every query rerun at render time, with the written answers the
handout asks for; it closes on a recap pulled from the vault notes.

## Layout

- `solution/kinship.pl`: exercise 1, the three derived relations (`ancestor/2`
  right-recursive, so it terminates without tabling).
- `solution/lists_graph.pl`: exercise 2, `my_append/3`, `my_member/2`, the
  graph, the handout's `path/2` kept as given, and `reach/2` with its visited list.
- `solution/negation.pl`: exercise 3, `flies/1` with `penguin/1` declared dynamic
  so the penguin can be asserted at the prompt.
- `solution/tabling.pl`: exercises 4 and 5, the tabled left-recursive
  `ancestor/2`, `descendant/2`, `childless/1`, and `materialise/1`, which prints
  any binary relation sorted.

## What the handout provides

A six-page PDF: installation of SWI-Prolog or the SWISH alternative, a table of
interpreter commands, a reminder on atoms, variables and the anonymous variable,
then the five exercises with their facts and `TODO` lines. It refers to a starter
`.pl` file that the course site does not link; the facts were typed from the PDF.

## Running it

```bash
cd solution
swipl kinship.pl          # ?- grandparent(ann, G).   ?- trace, grandparent(ann, G).
swipl lists_graph.pl      # ?- path(a, X).  (press ; and watch it cycle)   ?- reach(a, X).
swipl negation.pl         # ?- flies(tweety).  ?- assertz(penguin(tweety)).  ?- flies(tweety).
swipl tabling.pl          # ?- ancestor(ann, X).   ?- materialise(ancestor).
```

To see exercise 4.1's loop, comment out the `:- table` directive in `tabling.pl`,
reload, and interrupt the query with Ctrl-C.

## Where the explanation lives

This folder holds code. The concepts are in the Notes vault, under
`S7/Logic/Labs/Lab 6 - Prolog and Datalog.md` for the lab, and the concept notes
`SLD-Resolution`, `Prolog Search Strategy and Termination`, `Negation as Failure`
and `Tabling and Materialisation`.
