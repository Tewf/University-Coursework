# C++ TP7: Concurrent programming

Threads, shared state, mutexes, a producer-consumer buffer with condition variables, and atomics.

## State

All ten questions are done, the optional timing part included, each with its page under
`steps/`. Every run is a `debug` build, as the subject's note on optimisation asks, timings
included. The library (`solution/include/`, `solution/src/`) holds the three shared counters, the
two buffers and the producer and consumer templates; `solution/apps/` has one program per stage,
from `hello_threads` to `timing`. The `Buffer` class Q6 says to download was never on hand, so
`ThrowingBuffer` was written from the subject's description, with a mutex added so the run shows
refusals rather than memory corruption; Q8's `Buffer` is the monitor version. The handout's
workers loop forever; these make a fixed number of attempts so that `main` can join them. The 15
tests assert totals, never orderings, and passed 50 repetitions in a row. ThreadSanitizer
(`-fsanitize=thread`, GCC 13, run under `setarch -R` because it otherwise stops at start-up on
this kernel) reports one race, the deliberate one in `increment_unprotected`, and nothing else.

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
`S7/Programming/TP - C++/TP7 - Concurrency.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.
