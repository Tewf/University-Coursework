# C++ TP6: Templates

Function templates, specialisation, class templates with non-type parameters, and variadic templates.

## State

All ten questions are done, the two optional ones included, and each has its page under
`steps/`. The library is header-only (`solution/include/`, one header per topic, all in the
namespace `generic`), `apps/main.cpp` runs every question once, and 26 Google Test cases pass in
the `debug` and `asan` builds with no warning under `-Werror`. The `max` question 1 starts from is
printed in the handout, not shipped, so it was typed into `include/maximum.hpp`. Question 7 asks
for TP3's vector, whose `solution/` was still empty: it was rebuilt from TP3's questions as
`Vector<T>` rather than imported.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # once tests/ has a file
./build/debug/main                                     # one program per file in apps/
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP6 - Templates.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.
