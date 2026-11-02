#!/usr/bin/env bash
# Runs the evaluation of section 4 of the report: every method on the provided
# instances and on the generated ones, timed with the release build.
#   bash evaluation/run.sh     (from the project root; minutes, Held-Karp at 24 cities dominates)
# Writes evaluation/results/provided.csv and evaluation/results/generated.csv.
# Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
set -euo pipefail
cd "$(dirname "$0")/.."
bash build-TSPsolver.sh > /dev/null
mkdir -p evaluation/results
# Held-Karp up to 24 cities: 1.5 GB of tables, within the 4 GB reference machine.
./build/TSPevaluate solution/TSP-instances/coord/*.tsp solution/TSP-instances/lower_diag/*.tsp \
    --held-karp-up-to 24 > evaluation/results/provided.csv
./build/TSPevaluate evaluation/instances/small-*.tsp evaluation/instances/large-*.tsp \
    --held-karp-up-to 24 > evaluation/results/generated.csv
echo "evaluation: $(($(wc -l < evaluation/results/provided.csv) - 1)) and $(($(wc -l < evaluation/results/generated.csv) - 1)) rows written"
