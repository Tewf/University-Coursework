# C++ TP7: Concurrent programming

Threads, shared state, mutexes, a producer-consumer buffer with condition variables, and atomics.

## State

All ten questions are done, the optional timing part included. Every run is a `debug` build,
as the subject's note on optimisation asks, timings included. The library (`solution/include/`,
`solution/src/`) holds the three shared counters, the two buffers and the producer and consumer
templates; `solution/apps/` has one program per stage, from `hello_threads` to `timing`. The
`Buffer` class Q6 says to download was never on hand, so `ThrowingBuffer` was written from the
subject's description, with a mutex added so the run shows refusals rather than memory
corruption; Q8's `Buffer` is the monitor version. The handout's workers loop forever; these make
a fixed number of attempts so that `main` can join them. The 15 tests assert totals, never
orderings, and passed 50 repetitions in a row. ThreadSanitizer (`-fsanitize=thread`, GCC 13, run
under `setarch -R` because it otherwise stops at start-up on this kernel) reports one race, the
deliberate one in `increment_unprotected`, and nothing else.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the library in `include/` and `src/`, one program per stage in `apps/`, and Google Test in `tests/`. Nothing was provided but the subject ([`solution/from-provided-files.md`](solution/from-provided-files.md)).
- `solution-explained/` holds the step-by-step notebook, [`TP7-concurrency-explained.ipynb`](solution-explained/TP7-concurrency-explained.ipynb): per question, what was asked, what was done and why, the code of `solution/` shown where it answers it, and its run. Its C++ cells drive the library's counters and buffers with threads; the programs whose point is that runs differ are run several times from a shell, and the last cell rebuilds under ThreadSanitizer.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/include/counting.hpp`, `solution/src/counting.cpp` | the shared counter three ways: unprotected, mutex, atomic (Q4, Q5, Q9, Q10) |
| `solution/include/throwing_buffer.hpp`, `buffer.hpp` and their sources | the buffer that refuses (Q6, Q7) and the monitor (Q8) |
| `solution/include/producer_consumer.hpp` | the producer and consumer templates (Q6) |
| `solution/apps/` | `hello_threads` (Q1), `ten_threads` (Q2, Q3), `race` (Q4, Q5), `producer_consumer_throwing` (Q6, Q7), `producer_consumer` (Q8), `timing` (Q9, Q10) |
| `solution/tests/` | 15 cases, one file per unit |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # the unoptimised build the subject asks for
ctest --preset debug                                   # the 15 tests
./build/debug/timing                                   # one program per file in apps/
```

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP7-concurrency-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP7 - Concurrency.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.
