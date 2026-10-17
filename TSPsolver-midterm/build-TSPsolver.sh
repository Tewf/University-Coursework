#!/usr/bin/env bash
# Builds the solver and its tests into build/ with one command (subject, 2.1.1).
# AI-assisted with Claude Code (Anthropic) on 2026-10-05. DALIA D2, see the report.
set -euo pipefail
cd "$(dirname "$0")"
cmake -S solution -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTS=ON
cmake --build build --parallel
