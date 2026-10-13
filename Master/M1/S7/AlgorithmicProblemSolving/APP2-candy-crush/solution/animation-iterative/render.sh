#!/usr/bin/env bash
# Renders both films and copies them to media/. `./render.sh ql` for a draft.
set -euo pipefail
cd "$(dirname "$0")"

python iterative_model.py
if [[ ${1:-} == ql ]]; then
  args=(-ql); folder=480p15
else
  args=(--resolution 1920,1080 --frame_rate 30); folder=1080p30
fi
manim "${args[@]}" iterative_scenes.py FinalReport
manim "${args[@]}" iterative_scenes.py FirstReport
cp "media/videos/iterative_scenes/$folder/FinalReport.mp4" media/iterative-final-report.mp4
cp "media/videos/iterative_scenes/$folder/FirstReport.mp4" media/iterative-first-report.mp4
echo "films: media/iterative-final-report.mp4, media/iterative-first-report.mp4"
