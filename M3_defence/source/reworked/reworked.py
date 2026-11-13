"""The reworked deck: Yousra's part redrawn, Mohamed's slides kept, in one 9-slide deck for Canva.

Slide 1 is Yousra's title slide with the title she asked to change (her feedback of 13 November); the main deck uses
it too. Slides 2 to 4 rework her part: her scope and datasets slides become one,
the pipeline gets its own slide, and her two code screenshots of the cleaning become one figure. Slides 5 to 9 are
Mohamed's slides 6 to 10. Writes to_present/reworked/: the nine images, a PDF, and a PPTX whose speaker notes come
from to_rehearse/defence_script_reworked.md (slides 1 to 4) and defence_script.md (slides 5 to 9).

Run by build/build_deck.sh after charts.py and slides.py.
"""
import re
import sys
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.util import Emu

HERE = Path(__file__).resolve().parent                 # M3_defence/source/reworked/
DEFENCE = HERE.parent.parent                           # M3_defence/
sys.path.insert(0, str(HERE.parent / "slides_6-10_mohamed"))
from slides import BUILT, C, render                    # noqa: E402  the style and renderer of slides 6 to 10

OUT = DEFENCE / "to_present" / "reworked"
OUT.mkdir(parents=True, exist_ok=True)

ERA = "flex:1; border:4px solid #4A3A33; padding:18px; text-align:center; font-size:32px; line-height:1.35;"
CARD = "flex:1; text-align:center; font-size:30px; line-height:1.45;"
Y = (HERE.parent / "slides_1-5_yousra").as_uri()
SLIDES = {
# Yousra's title slide with the title she asked to change: her names, course and film strips kept, the old title
# covered by a band of her background colour, and the claim moved to the subtitle with its number.
1: f"""
<img src="{Y}/1.webp" style="position:absolute; inset:0; width:1920px; height:1080px;">
<div style="position:absolute; left:0; right:0; top:270px; height:350px;
  background:linear-gradient(180deg, rgba(255,244,230,0) 0%, #FFF4E6 18%, #FFF4E6 82%, rgba(255,244,230,0) 100%);"></div>
<div style="position:absolute; left:0; right:0; top:320px; text-align:center;">
  <h1 style="padding-top:0; font-size:72px;">Genre popularity before, during<br>and after the pandemic</h1>
  <p class="sub" style="font-size:34px; margin-top:22px;">TMDB's 10 000 most popular films a year, 2018-2023:
  no genre's share moved by more than 2.5 points</p>
</div>
""",
2: f"""
<h1>Scope and data: TMDB's most popular films, in three eras</h1>
<p class="sub" style="font-size:32px; max-width:1500px; margin:22px auto 0;">Films released between 2018 and 2023, mined to
contrast how genre popularities evolved before, during and after the pandemic. One row is one film.</p>
<div style="position:absolute; left:160px; right:160px; top:330px; display:flex; gap:40px;">
  <div style="{ERA}"><b>2018-19</b><br>before</div>
  <div style="{ERA} border-color:#B5651D;"><b class="amber">2020-21</b><br>during</div>
  <div style="{ERA}"><b>2022-23</b><br>after</div>
</div>
<div style="position:absolute; left:120px; right:120px; top:560px; display:flex; gap:70px;">
  <div style="{CARD}"><b style="font-size:40px;">Main table</b><br>the 10 000 most popular films<br>of each year<br>
    <b class="amber" style="font-size:40px;">60 000 films</b>, 10 columns</div>
  <div style="{CARD}"><b style="font-size:40px;">Genres</b><br>TMDB's list of genres<br><br>
    <b class="amber" style="font-size:40px;">19 genres</b></div>
  <div style="{CARD}"><b style="font-size:40px;">Release counts</b><br>films released per genre and year,<br>whatever the popularity<br>
    <b class="amber" style="font-size:40px;">126 rows</b>, for our check</div>
</div>
""",
3: f"""
<h1>What we did: the course pipeline, end to end</h1>
<img src="{C}/pipeline.png" style="position:absolute; left:60px; top:260px; width:1800px;">
<p class="sub" style="position:absolute; left:0; right:0; top:860px; font-size:32px;">
  Every API response is cached, so the pull reruns offline; the key is read from <b>.env</b>, never from the code.</p>
""",
4: f"""
<h1>Cleaning: the gaps hid behind placeholders</h1>
<p class="sub" style="font-size:32px;">pandas found no missing value: an average of 0 meant that nobody voted</p>
<img src="{C}/cleaning.png" style="position:absolute; left:60px; top:250px; width:1150px;">
<div style="position:absolute; left:1290px; top:330px; width:560px; font-size:32px; line-height:1.8;">
  <span class="amber">&#9632;</span> value corrected<br>
  <span style="color:#6B5B53;">&#9632;</span> flagged, kept<br>
  <span style="color:#4A3A33;">&#9632;</span> dropped
  <p style="margin-top:70px; font-size:44px; line-height:1.3; text-align:center;">60 000<br>&darr;<br>
    <b class="amber" style="font-size:60px;">53 276 films</b></p>
</div>
""",
}


def parts(name):
    """The speaker's words of each slide of one script, keyed by slide number."""
    text = (DEFENCE / "to_rehearse" / name).read_text()
    notes = {}
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        m = re.match(r"Slide (\d+):", part)
        if m:
            body = part.partition("\n")[2].strip()
            notes[int(m.group(1))] = "\n\n".join(" ".join(p.split()) for p in body.split("\n\n") if p.strip())
    return notes


def notes_by_slide():
    """Slides 1 to 4 from the reworked script; slides 5 to 9 are slides 6 to 10 of the original script."""
    notes = {n: t for n, t in parts("defence_script_reworked.md").items() if n <= 4}
    notes.update({n - 1: t for n, t in parts("defence_script.md").items() if n >= 6})
    return notes


if __name__ == "__main__":
    render(SLIDES, BUILT / "reworked")
    sources = {n: BUILT / "reworked" / f"{n}.png" for n in SLIDES}
    sources.update({n: BUILT / "slides" / f"{n + 1}.png" for n in range(5, 10)})
    images = []
    for n in range(1, 10):
        path = OUT / f"{n:02d}.jpg"
        Image.open(sources[n]).convert("RGB").resize((1920, 1080)).save(path, quality=88)
        images.append(path)
    pages = [Image.open(p) for p in images]
    pages[0].save(OUT / "defence_deck_reworked.pdf", save_all=True, append_images=pages[1:], resolution=96)

    deck = Presentation()
    deck.slide_width, deck.slide_height = Emu(12192000), Emu(6858000)   # 16:9
    notes = notes_by_slide()
    for n, path in enumerate(images, start=1):
        slide = deck.slides.add_slide(deck.slide_layouts[6])            # blank
        slide.shapes.add_picture(str(path), 0, 0, deck.slide_width, deck.slide_height)
        slide.notes_slide.notes_text_frame.text = notes.get(n, "")
    deck.save(OUT / "defence_deck_reworked.pptx")
    print(f"written {OUT}: 9 images, PDF, PPTX ({len(notes)} slides with notes)")
