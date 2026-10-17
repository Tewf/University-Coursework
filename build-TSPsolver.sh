#!/usr/bin/env bash
# automated script to configure and compile the solver along with its unit tests.
# human-written, ai-augmented (dalia d2) with claude fable 5.1

set -euo pipefail
cd "$(dirname "$0")"
cmake -S solution -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTS=ON
cmake --build build --parallel
