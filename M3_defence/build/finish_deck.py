"""Finish the reveal.js export of source/defence_slides.ipynb, which nbconvert cannot do itself.

- declares the 5-minute slot on <html>, so the deck checks apply the short-slot rules;
- marks the slides that are not content: the first "title", the closing restatement "point", "questions", "backup";
- gives each figure the alt text written in its code cell's metadata ("alt");
- keeps headlines in sentence case and table text at 24 px, readable from the back of a room.
"""
import html
import re
from pathlib import Path

import nbformat

HERE = Path(__file__).resolve().parent.parent          # M3_defence/
DECK = HERE / "to_present" / "defence_slides.slides.html"
PLACEHOLDER = 'alt="No description has been provided for this image"'

text = DECK.read_text()
nb = nbformat.read(HERE / "source" / "defence_slides.ipynb", 4)

alts = [c.metadata["alt"] for c in nb.cells if c.cell_type == "code" and "alt" in c.metadata]
assert text.count(PLACEHOLDER) == len(alts), f"{text.count(PLACEHOLDER)} images for {len(alts)} alt texts"
for alt in alts:
    text = text.replace(PLACEHOLDER, f'alt="{html.escape(alt)}"', 1)

text = text.replace("<html", '<html data-minutes="5"', 1)
text = text.replace(".reveal table {\n  font-size: var(--jp-ui-font-size1);\n}", ".reveal table {\n  font-size: 24px;\n}")
text = text.replace("</head>", "<style>.reveal h1, .reveal h2 { text-transform: none; } "
                                ".reveal .anchor-link { display: none; }</style></head>", 1)

HEADLINE = re.compile(r"<h[12][^>]*>(.*?)<a class=\"anchor-link\"", re.S)
first = None


def mark(match):
    """Add the class that says what kind of slide this is, from its headline."""
    global first
    body = match.group(1)
    title = HEADLINE.search(body)
    title = title.group(1).strip() if title else ""
    if first is None:
        first, kind = title, "title"
    elif title == first:
        kind = "point"
    elif title == "Questions":
        kind = "questions"
    elif title.startswith("Backup"):
        kind = "backup"
    else:
        return match.group(0)
    return f'<section><section class="{kind}">{body}</section></section>'


text = re.sub(r"<section><section>(.*?)</section></section>", mark, text, flags=re.S)
DECK.write_text(text)
print("finished", DECK.name)
