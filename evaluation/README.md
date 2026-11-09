# evaluation/

The performance evaluation of the report's section 4: every method of the solver on the provided instances and on
generated ones, timed with the release build. Every number and figure of section 4 is computed from the files here.

| File | Role |
|---|---|
| `generate.py` | writes `instances/` with the course's generator (`provided-files/instance_generator.py`), seeded so the files come out the same |
| `instances/` | 48 random `EUC_2D` instances on a 1000 x 1000 square: `small-<n>-<i>` for n = 6 to 24, where Held-Karp gives the optimum; `large-<n>-<i>` for n = 50 to 2000; 3 per size; `limit-27-0`, one instance at Held-Karp's limit on the reference machine, timed alone |
| `optima.csv` | the published optimum of each provided instance (TSPLIB 95, Reinelt 1991) |
| `run.sh` | builds, runs `build/TSPevaluate` on both sets, writes `results/provided.csv` and `results/generated.csv` |
| `summarise.py` | turns the two CSVs into the data of the report's figures and table, in `results/figures/`, and prints the figures the text quotes |
| `results/` | what the two scripts wrote on the machine of `../reference-machines.md` |

```bash
python3 evaluation/generate.py        # only to remake instances/
bash evaluation/run.sh                # minutes: Held-Karp at 24 cities dominates
python3 evaluation/summarise.py
```

In the hand-in archive, `run.sh` needs the provided instances and `generate.py` the provided generator back first, as the archive's root `README.md` (`handin/archive-README.md` in the repository), says.

How a time is taken: one solve is repeated until the runs add up to 0.2 s, and the mean is kept, so the clock's
resolution does not decide a time of a few microseconds. The random method uses one fixed seed, so its row is one
draw, not a mean over draws.

Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
