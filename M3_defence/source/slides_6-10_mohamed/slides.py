"""Mohamed's five slides (6 to 10), as 1920x1080 PNGs in the style of Yousra's Canva deck (slides 1 to 5).

Run by build/build_deck.sh after charts.py: reads build/out/charts/ and photos/, writes build/out/slides/6.png to 10.png.
Needs google-chrome and the Lato font. The photos were generated with ComfyUI (DreamShaper XL turbo) on 2026-11-13.
"""
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent             # M3_defence/source/slides_6-10_mohamed/
BUILT = HERE.parent.parent / "build" / "out"        # M3_defence/build/out/, ignored by git
OUT = BUILT / "slides"
C, F = (BUILT / "charts").as_uri(), (HERE / "photos").as_uri()

CSS = """
* { box-sizing: border-box; margin: 0; }
body { width: 1920px; height: 1080px; background: #FFF4E6; color: #4A3A33; font-family: Lato, sans-serif;
       overflow: hidden; position: relative; }
h1 { font-weight: 700; font-size: 64px; text-align: center; padding-top: 70px; line-height: 1.15; }
.sub { text-align: center; font-size: 30px; margin-top: 18px; color: #6B5B53; }
.amber { color: #B5651D; } b { font-weight: 700; }
.card { border: 6px solid #4A3A33; padding: 34px 40px; font-size: 34px; line-height: 1.45; text-align: center; }
.photo { object-fit: cover; border-radius: 6px; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 0.85em; background: #F6E4CE; padding: 0 6px; border-radius: 4px; white-space: nowrap; }
"""

SLIDES = {
6: f"""
<h1>Frequent itemsets: the romantic TV comedy took off</h1>
<p class="sub">genre combinations counted per era in DuckDB; Apriori finds the same 37 itemsets</p>
<img src="{C}/itemsets.png" style="position:absolute; left:70px; top:250px; width:1080px;">
<div class="card" style="position:absolute; left:1230px; top:300px; width:620px;">
  After the pandemic<br><br>
  <b>Comedy + TV Movie &rarr; Romance</b><br><br>
  confidence <b class="amber">0.80</b><br>lift <b class="amber">8</b>
</div>
<img class="photo" src="{F}/reels_window.jpg" style="position:absolute; left:1230px; top:790px; width:620px; height:230px;">
""",
7: f"""
<h1>k-means: seven clusters on genres, popularity and votes</h1>
<p class="sub">19 genres + log popularity + log votes, standardised &middot; k = 7 &middot; the era is counted afterwards, never a feature</p>
<img src="{C}/kmeans.png" style="position:absolute; left:110px; top:270px; width:1700px;">
<p style="position:absolute; left:0; right:0; top:840px; text-align:center; font-size:48px;">
  The era barely changes them: Cramér's V = <b class="amber">0.036</b></p>
<p class="sub" style="position:absolute; left:0; right:0; top:930px; font-size:30px;">
  Popularity and votes grow with a film's age, so the cluster names carry part of the age effect.</p>
""",
8: f"""
<h1>Our check: a list ranked today exaggerates the past</h1>
<img class="photo" src="{F}/projector.jpg" style="position:absolute; left:80px; top:230px; width:620px; height:440px;">
<p style="position:absolute; left:80px; top:700px; width:620px; font-size:32px; line-height:1.45; text-align:center;">
  Popularity is measured in 2026:<br>a 2018 film is ranked at age 8,<br>a 2023 film at age 3.<br>
  So we counted <b>all releases</b> per genre and year.</p>
<img src="{C}/survival.png" style="position:absolute; left:780px; top:190px; width:1000px;">
<p style="position:absolute; left:760px; width:1100px; top:930px; text-align:center; font-size:38px;">
  16 of 19 genres <b>agree in direction</b>; <b class="amber">our lists exaggerate the shifts</b></p>
<p class="sub" style="position:absolute; left:760px; width:1100px; top:1000px; font-size:26px;">8 of 19 genres shown, with the 3 that flip</p>
""",
9: f"""
<h1>Lessons learned</h1>
<img class="photo" src="{F}/reels_table.jpg" style="position:absolute; left:80px; top:230px; width:560px; height:760px;">
<ol style="position:absolute; left:720px; top:240px; width:1120px; font-size:38px; line-height:1.45; padding-left:50px;">
  <li style="margin-bottom:38px;">A complete table can hide its gaps: <b>a 0 or an empty list is a placeholder</b>.</li>
  <li style="margin-bottom:38px;">With 52 000 films every test is significant: <b>report the strength, not the p-value</b>.</li>
  <li style="margin-bottom:38px;">A list ranked today is not a sample of the past: <b>compare it with all releases</b>.</li>
  <li>An API's answer changes: two pulls differed by 6 301 films, <b>so we cache everything</b>.</li>
</ol>
""",
10: f"""
<img src="{F}/empty_cinema.jpg" style="position:absolute; inset:0; width:1920px; height:1080px; object-fit:cover;">
<div style="position:absolute; inset:0; background:linear-gradient(180deg, rgba(255,244,230,0.96) 0%, rgba(255,244,230,0.92) 45%, rgba(255,244,230,0.0) 80%);"></div>
<div style="position:relative; z-index:2;"><h1 style="padding-top:140px; font-size:72px;">Genre shares moved by 2.5 points at most</h1>
<p class="sub" style="font-size:36px; margin-top:30px; line-height:1.4;">between 2018-19 and 2022-23, among each year's 10 000 most popular films on TMDB.<br>
The romantic TV comedy grew almost six times; all releases shift the same way, but less.</p>
<p style="text-align:center; font-size:46px; margin-top:70px; font-weight:700;">Thank you. Questions?</p></div>
""",
}

def render(slides, out):
    """Write each slide body as one HTML page in this deck's style, then screenshot it at 1920x1080."""
    out.mkdir(parents=True, exist_ok=True)
    for n, body in slides.items():
        html = out / f"{n}.html"
        html.write_text(f"<!doctype html><meta charset='utf-8'><style>{CSS}</style><body>{body}</body>")
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--window-size=1920,1080",
                        f"--screenshot={out / f'{n}.png'}", html.as_uri()],
                       check=True, capture_output=True)
        print(out / f"{n}.png")


if __name__ == "__main__":
    render(SLIDES, OUT)
