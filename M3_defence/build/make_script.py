"""Print the defence script with each slide beside its speaker's words.

Reads to_rehearse/defence_script.md (written by hand, one `## Slide N: title` part per slide) and the slide images in
to_present/slides/, and writes build/out/defence_script.html; build_deck.sh prints it to to_rehearse/defence_script.pdf.
A line in [brackets] is a gesture: shown in grey, not counted as spoken.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # M3_defence/
OUT = ROOT / "build" / "out"
OUT.mkdir(parents=True, exist_ok=True)

text = (ROOT / "to_rehearse" / "defence_script.md").read_text()
parts = re.split(r"^## ", text, flags=re.M)
intro, slides, tail = parts[0], [p for p in parts[1:] if p.startswith("Slide ")], [p for p in parts[1:]
                                                                                   if not p.startswith("Slide ")]


def para(line):
    line = html.escape(line)
    line = re.sub(r"\[([^\]]+)\]", r'<span class="cue">[\1]</span>', line)
    line = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", line)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", line)


blocks = []
for part in slides:
    head, _, body = part.partition("\n")
    n = int(re.match(r"Slide (\d+)", head).group(1))
    paras = [" ".join(p.split()) for p in body.strip().split("\n\n") if p.strip()]
    words = "".join(f"<p>{para(p)}</p>" for p in paras)
    blocks.append(f'<section><img src="../../to_present/slides/{n:02d}.jpg" alt="slide {n}">'
                  f"<div><h2>{html.escape(head)}</h2>{words}</div></section>")

page = f"""<!doctype html><meta charset="utf-8"><title>Defence script</title>
<style>
body {{ font-family: Lato, sans-serif; color: #2b2522; margin: 1.5cm; line-height: 1.5; }}
section {{ display: grid; grid-template-columns: 9cm 1fr; gap: 0.8cm; margin-bottom: 0.9cm; break-inside: avoid; }}
img {{ width: 9cm; border: 1px solid #ccc; }}
h2 {{ font-size: 1.05em; margin: 0 0 0.3em; }} p {{ margin: 0 0 0.45em; }}
.cue {{ color: #8a8a8a; }} code {{ font-size: 0.9em; }}
</style>
<h1>Defence script</h1><p>{para(" ".join(intro.split("\n", 2)[-1].split()))}</p>
{"".join(blocks)}"""
(OUT / "defence_script.html").write_text(page)
print(f"written build/out/defence_script.html: {len(slides)} slides")
