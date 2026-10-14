#!/usr/bin/env bash
# Builds the solver and its tests with one command, as the subject asks
# (section 2.1.1): afterwards build/TSPsolver and build/tests exist next to
# this script. The sources are in solution/; see solution/README.md for the
# presets used during development.
#
# Human-written, AI-augmented (DALIA D2) with Claude Fable 5.1 (Anthropic) on
# 2026-10-05.
set -euo pipefail
cd "$(dirname "$0")"
cmake -S solution -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTS=ON
cmake --build build --parallel
