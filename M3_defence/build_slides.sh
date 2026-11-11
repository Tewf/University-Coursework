#!/bin/bash
# Rebuild the defence deck: run defence_slides.ipynb on a fresh kernel, export it to reveal.js slides
# (code hidden), declare the 5-minute slot, and keep headlines in sentence case.
# Run from anywhere: bash M3_defence/build_slides.sh. Open defence_slides.slides.html; press S for the notes.
# Needs jupyter and google-chrome; make_script.py prints the script from the executed notebook.
set -euo pipefail
cd "$(dirname "$0")"
jupyter nbconvert --to notebook --execute --inplace defence_slides.ipynb
jupyter nbconvert --to slides --no-input --no-prompt \
  --SlidesExporter.reveal_theme=white --SlidesExporter.reveal_transition=none defence_slides.ipynb
sed -i '0,/<html\b/s//<html data-minutes="5"/' defence_slides.slides.html
sed -i 's|</head>|<style>.reveal h1, .reveal h2 { text-transform: none; }</style></head>|' defence_slides.slides.html
# An offline copy: one PDF page per reveal step, for a room without internet (reveal.js loads from a CDN).
google-chrome --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=15000 \
  --print-to-pdf=defence_slides.pdf "file://$PWD/defence_slides.slides.html?print-pdf" 2>/dev/null
# The script: each slide beside its speaker's words, from the same notebook.
python make_script.py
echo "written M3_defence/defence_slides.slides.html, defence_slides.pdf, defence_script.html and defence_script.md"
