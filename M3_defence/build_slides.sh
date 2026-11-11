#!/bin/bash
# Rebuild the defence deck: run defence_slides.ipynb on a fresh kernel, export it to reveal.js slides
# (code hidden), finish it, print it to PDF, and print the speakers' script beside the slides.
# Run from anywhere: bash M3_defence/build_slides.sh. Open defence_slides.slides.html; press S for the notes.
# Needs jupyter and google-chrome; make_script.py prints the script from the executed notebook.
set -euo pipefail
cd "$(dirname "$0")"
jupyter nbconvert --to notebook --execute --inplace defence_slides.ipynb
jupyter nbconvert --to slides --no-input --no-prompt \
  --SlidesExporter.reveal_theme=white --SlidesExporter.reveal_transition=none defence_slides.ipynb
python finish_deck.py   # the slot, slide kinds, alt texts, type sizes
# An offline copy: one PDF page per reveal step, for a room without internet (reveal.js loads from a CDN).
google-chrome --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
  --print-to-pdf=defence_slides.pdf "file://$PWD/defence_slides.slides.html?print-pdf" 2>/dev/null
# The script: each slide beside its speaker's words, from the same notebook.
python make_script.py
google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=defence_script.pdf \
  "file://$PWD/defence_script.html" 2>/dev/null
echo "written M3_defence/: defence_slides.slides.html and .pdf, defence_script.html, .pdf and .md"
