# Reference machines

The machines the solver has been run and measured on. Limits that depend on
the hardware are computed when the program runs, not fixed in the code, so a
figure quoted in a comment or in the report is true only of the machine named
here. Add a row when you measure on yours.

## The machines

| Who | Machine | CPU | Memory | OS, compiler |
|---|---|---|---|---|
| Mohamed Ali Tewfik Hamlil | laptop | Intel Core i5-12450H: 8 cores (4 performance, 4 efficient), 12 threads, up to 4.4 GHz, 12 MiB L3 | 32 GB DDR5-4800, dual channel (31 GiB usable); STREAM triad 52.5 GB/s | Ubuntu 24.04, g++ 13.3 |

## What the solver computes on each

| Who | `heldKarpMaxCities()` | Tables at that size | Held-Karp time at that size |
|---|---|---|---|
| Mohamed | 27 (24 before it was computed) | 14.0 GB of the 16.7 GB budget; 28 cities would need 29.0 GB | 1 min 17 s and 13.0 GiB at peak, on `evaluation/instances/limit-27-0.tsp`, release build, 2026-11-02; 6.9 s at 24 cities |

The budget is `heldKarpMemoryFraction` (0.5) of physical memory; the formula
and the settings are in `solution/include/SolvingMethods/Exact/HeldKarp.h`.

Generated with Claude Code (Anthropic) on 2026-10-13 and 2026-11-02. DALIA D3, see the report.
