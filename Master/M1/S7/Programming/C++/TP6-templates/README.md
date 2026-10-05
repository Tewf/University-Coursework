# C++ TP6: Templates

Function templates, specialisation, class templates with non-type parameters, and variadic templates.

## State

All ten questions are done, the two optional ones included. The library is header-only
(`solution/include/`, one header per topic, all in the namespace `generic`), `apps/main.cpp`
runs every question once, and 26 Google Test cases pass in the `debug` and `asan` builds with no
warning under `-Werror`. The `max` question 1 starts from is printed in the handout, not shipped,
so it was typed into `include/maximum.hpp`. Question 7 asks for TP3's vector, whose `solution/`
was still empty: it was rebuilt from TP3's questions as `Vector<T>` rather than imported.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), header-only, with one header per topic in `include/`, the demo in `apps/`, and Google Test in `tests/`. Nothing was provided but the subject ([`solution/from-provided-files.md`](solution/from-provided-files.md)).
- `solution-explained/` holds the step-by-step notebook, [`TP6-templates-explained.ipynb`](solution-explained/TP6-templates-explained.ipynb): per question, what was asked, what was done and why, the template of `solution/` shown where it answers it, and its run. Its C++ cells instantiate the templates directly; the calls the compiler must refuse are made in the cells and refused there.

| Path in `solution/include/` | Holds |
|---|---|
| `maximum.hpp` | `max` of two (Q1) and of any number (Q9) |
| `arithmetic.hpp` | `add` and its `std::vector<int>` specialisation (Q2, Q3), `average` (Q4) |
| `map.hpp` | `map` over a function pointer (Q5) |
| `pair.hpp` | `Pair<T1, T2>` (Q6) |
| `vector.hpp` | `Vector<T>`, TP3's vector made generic (Q7) |
| `matrix.hpp` | `Matrix<Rows, Cols>` (Q8) |
| `print.hpp` | the variadic `print` (Q10) |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # the 26 tests
./build/debug/main                                     # every question once
```

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP6-templates-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP6 - Templates.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.
