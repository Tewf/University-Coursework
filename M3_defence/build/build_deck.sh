#!/bin/bash
# Rebuild the defence from its sources. Slides 1 to 5 are Yousra's Canva export, taken as they are; slides 6 to 10
# are drawn from the results tables (charts.py) and laid out in her style (slides.py). Writes the ten slide images
# and the deck PDF to to_present/, then the script and the explanation of the project to to_rehearse/.
# Run from anywhere: bash M3_defence/build/build_deck.sh. Needs the project's Python env, qpdf, pandoc, google-chrome, Lato.
set -euo pipefail
cd "$(dirname "$0")/.."   # M3_defence/
PY=${PYTHON:-python}
Y=source/slides_1-5_yousra; M=source/slides_6-10_mohamed
mkdir -p build/out/charts to_present/slides
$PY $M/charts.py ../M3_pipeline/results/tables build/out/charts
$PY $M/slides.py
# The reworked deck: Yousra's part redrawn (slides 1 to 4), as images, PDF and a PPTX with notes for Canva. It also
# renders the new title slide, which replaced the old title in the main deck on Yousra's feedback.
dot -Tpng -Gdpi=150 source/reworked/pipeline.dot -o build/out/charts/pipeline.png
$PY source/reworked/reworked.py
# The ten pages as images, numbered as presented.
$PY - <<'PYEOF'
from PIL import Image
for n in range(1, 11):
    src = ("build/out/reworked/1.png" if n == 1 else f"source/slides_1-5_yousra/{n}.webp" if n <= 5
           else f"build/out/slides/{n}.png")
    Image.open(src).convert("RGB").resize((1920, 1080)).save(f"to_present/slides/{n:02d}.jpg", quality=88)
# Slides 6 to 10 at Yousra's page size, 1440 x 810 pt, so the deck has one page size.
pages = [Image.open(f"build/out/slides/{n}.png").convert("RGB") for n in range(6, 11)]
pages[0].save("build/out/slides_6-10.pdf", save_all=True, append_images=pages[1:], resolution=96)
Image.open("build/out/reworked/1.png").convert("RGB").save("build/out/title.pdf", resolution=96)
PYEOF
# The deck: the new title slide, her vector pages 2 to 5, then ours.
qpdf --empty --pages build/out/title.pdf $Y/canva_export.pdf 2-5 build/out/slides_6-10.pdf -- to_present/defence_deck.pdf
# The script: each slide beside its speaker's words.
$PY build/make_script.py
google-chrome --headless --disable-gpu --no-pdf-header-footer --allow-file-access-from-files \
  --print-to-pdf=to_rehearse/defence_script.pdf "file://$PWD/build/out/defence_script.html" 2>/dev/null
# The project explained from scratch, a lesson: Markdown to HTML (pandoc), then PDF with every answer shown.
(cd to_rehearse && pandoc project_explained.md -s --embed-resources --resource-path=. \
  --metadata pagetitle="Acquire, clean and mine" -H ../build/explain_head.html -o project_explained.html)
google-chrome --headless --disable-gpu --no-pdf-header-footer --virtual-time-budget=5000 \
  --print-to-pdf=to_rehearse/project_explained.pdf "file://$PWD/to_rehearse/project_explained.html?print" 2>/dev/null
echo "written M3_defence/to_present/ (deck PDF, ten slide images) and M3_defence/to_rehearse/ (script, explanation)"
