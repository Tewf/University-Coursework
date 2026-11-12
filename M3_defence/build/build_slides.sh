#!/bin/bash
# Rebuild the defence from its source: run source/defence_slides.ipynb on a fresh kernel, export it to reveal.js
# slides (code hidden) in to_present/, finish it and print it to PDF, then print the speakers' script beside the
# slides in to_rehearse/, with the explanation of the project. Run from anywhere: bash M3_defence/build/build_slides.sh.
# Needs jupyter, pandoc and google-chrome.
set -euo pipefail
cd "$(dirname "$0")/.."   # M3_defence/
jupyter nbconvert --to notebook --execute --inplace source/defence_slides.ipynb
jupyter nbconvert --to slides --no-input --no-prompt --output-dir to_present \
  --SlidesExporter.reveal_theme=white --SlidesExporter.reveal_transition=none source/defence_slides.ipynb
python build/finish_deck.py   # the slot, slide kinds, alt texts, type sizes
# An offline copy: one PDF page per reveal step, for a room without internet (reveal.js loads from a CDN).
google-chrome --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
  --print-to-pdf=to_present/defence_slides.pdf "file://$PWD/to_present/defence_slides.slides.html?print-pdf" 2>/dev/null
# The script: each slide beside its speaker's words, from the same notebook.
python build/make_script.py
google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=to_rehearse/defence_script.pdf \
  "file://$PWD/to_rehearse/defence_script.html" 2>/dev/null
# The project explained from scratch, a lesson: Markdown to HTML (pandoc), then PDF with every answer shown.
(cd to_rehearse && pandoc project_explained.md -s --embed-resources --resource-path=. \
  --metadata pagetitle="Acquire, clean and mine" -H ../build/explain_head.html -o project_explained.html)
google-chrome --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=5000 \
  --print-to-pdf=to_rehearse/project_explained.pdf "file://$PWD/to_rehearse/project_explained.html?print" 2>/dev/null
echo "written M3_defence/to_present/ (deck, PDF) and M3_defence/to_rehearse/ (script, explanation: PDF, HTML)"
