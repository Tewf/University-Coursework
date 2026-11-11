"""Print the defence script from source/defence_slides.ipynb: each slide on the left, its speaker's words on the right.

Writes to_rehearse/defence_script.html (to read on screen; build_slides.sh prints it to defence_script.pdf) and
to_rehearse/defence_script.md (plain text). A line in [brackets] is a gesture: shown in grey, not counted as spoken.
The words come from the slides' notes cells, so the script never drifts from the deck. Run after the notebook
has been executed: bash build_slides.sh does both.
"""
import html
import re
from pathlib import Path

import nbformat
from nbconvert.filters.markdown import markdown2html

HERE = Path(__file__).resolve().parent.parent          # M3_defence/
OUT = HERE / "to_rehearse"
nb = nbformat.read(HERE / "source" / "defence_slides.ipynb", 4)

# Group cells into slides: a "slide" cell opens one; fragments and "-" cells join it; notes are the script.
slides = []
for cell in nb.cells:
    kind = cell.metadata.get("slideshow", {}).get("slide_type", "-")
    if kind == "skip":
        continue
    if kind == "slide":
        slides.append({"parts": [], "notes": [], "title": cell.source.splitlines()[0].lstrip("# ").strip()})
    if kind == "notes":
        slides[-1]["notes"].append(cell.source)
    elif cell.cell_type == "markdown":
        slides[-1]["parts"].append(markdown2html(cell.source))
    else:
        for out in cell.get("outputs", []):
            png = out.get("data", {}).get("image/png")
            if png:
                alt = html.escape(cell.metadata.get("alt", "figure of this slide"))
                slides[-1]["parts"].append(f'<img src="data:image/png;base64,{png}" alt="{alt}">')

spoken = [s for s in slides if s["notes"]]
CUE = re.compile(r"\[[^\]]*\]")
words = sum(len(CUE.sub("", n.split("\n\n", 1)[-1]).split()) for s in spoken for n in s["notes"])

rows = []
for number, s in enumerate(spoken, 1):
    script = "".join(markdown2html(CUE.sub(lambda m: f"*{m.group(0)}*", n)) for n in s["notes"])
    rows.append(f'<section><div class="slide"><span class="n">{number}</span>{"".join(s["parts"])}</div>'
                f'<div class="say">{script}</div></section>')

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Defence script</title>
<style>
body {{ font: 15px/1.55 system-ui, sans-serif; color: #1F2328; background: #fff; margin: 0 auto; max-width: 1400px; padding: 16px; }}
h1 {{ font-size: 22px; }}
section {{ display: grid; grid-template-columns: 1.15fr 1fr; gap: 24px; border-top: 2px solid #E8EEF8; padding: 14px 0;
          break-inside: avoid; }}
.slide {{ border: 1px solid #D0D7DE; border-radius: 6px; padding: 10px 14px; position: relative; font-size: 13px; }}
.slide h1, .slide h2 {{ font-size: 17px; margin: 4px 0 8px; }}
.slide img {{ max-width: 100%; }}
.slide table {{ border-collapse: collapse; }} .slide td, .slide th {{ border-bottom: 1px solid #D0D7DE; padding: 2px 6px; }}
.n {{ position: absolute; top: 6px; right: 10px; color: #55575F; }}
.say {{ font-size: 16px; }} .say p {{ margin: 0 0 6px; }} .say strong {{ color: #2F5DA8; }} .say em {{ color: #55575F; }}
.anchor-link {{ display: none; }}
@media (max-width: 800px) {{ section {{ grid-template-columns: 1fr; }} }}
@page {{ size: A4 landscape; margin: 12mm; }}
@media print {{ section {{ grid-template-columns: 1.15fr 1fr; }} body {{ font-size: 13px; }} .say {{ font-size: 14px; }} }}
</style></head><body>
<h1>Defence script: {len(spoken)} slides, {words} spoken words, about {words / 140:.1f} minutes at 140 words a minute</h1>
{"".join(rows)}
</body></html>"""
(OUT / "defence_script.html").write_text(page)

text = [f"# Defence script\n\n{len(spoken)} slides, {words} spoken words, about {words / 140:.1f} minutes.\n"]
for number, s in enumerate(spoken, 1):
    text.append(f"## Slide {number}: {s['title']}\n\n" + "\n\n".join(s["notes"]) + "\n")
(OUT / "defence_script.md").write_text("\n".join(text))
print(f"written defence_script.html and defence_script.md: {len(spoken)} slides, {words} words")
