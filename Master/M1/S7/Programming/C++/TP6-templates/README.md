# C++ TP6: Templates

Function templates, specialisation, class templates with non-type parameters, and variadic templates.

## State

Not started; `solution/` is the blank template. The `max` Q1 starts from is printed in the handout, not shipped as a file; templates live in headers, so `src/` may stay empty and the library header-only.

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
