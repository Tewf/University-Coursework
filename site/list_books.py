#!/usr/bin/env python3
"""Write the "Explained books" list of every course page from the books on disk.

    python3 site/list_books.py            # every index.html under Master/M1/S7

A course page (an index.html under Master/M1/S7) lists every rendered book
beneath it, a `solution-explained/_quarto.yml` whose `_book/index.html` exists,
as a link to that page, titled as the book titles itself. The list sits between
`<!-- books -->` and `<!-- /books -->`, replaced on each run and inserted before
`</main>` the first time, so nothing on the page is written by hand twice.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- books -->", "<!-- /books -->"
TITLE = re.compile(r'^\s*title:\s*"?(.*?)"?\s*$', re.M)

def books_under(folder):
    """(relative link to the rendered book, its title) for every book beneath folder, in path order."""
    found = []
    for yml in sorted(folder.glob("**/solution-explained/_quarto.yml")):
        if any(part.startswith("past-year") for part in yml.parts) or not (yml.parent / "_book" / "index.html").exists():
            continue
        title = TITLE.search(yml.read_text(encoding="utf-8"))
        found.append((str((yml.parent / "_book" / "index.html").relative_to(folder)), title.group(1) if title else yml.parent.parent.name))
    return found

def block(books):
    items = "\n".join(f'    <li><a href="{link}">{title}</a></li>' for link, title in books)
    return f"""{START}
  <h2>Explained books</h2>
  <p>One Quarto book per practical, rendered here: what it asks, what each step decided and why, the code shown from the solution and run, and a recap of the course notes it leans on.</p>
  <ul>
{items}
  </ul>
{END}"""

def update(page):
    books = books_under(page.parent)
    html = page.read_text(encoding="utf-8")
    if START in html:
        html = html[: html.index(START)] + (block(books) if books else "").rstrip() + html[html.index(END) + len(END):]
    elif books:
        html = html.replace("</main>", block(books) + "\n\n</main>", 1)
    else:
        return 0
    page.write_text(html, encoding="utf-8")
    return len(books)

if __name__ == "__main__":
    for page in sorted((ROOT / "Master/M1/S7").glob("**/index.html")):
        if "_book" in page.parts or "past-year" in page.parts or "solution" in page.parts:
            continue
        n = update(page)
        if n:
            print(f"{n:3d} books  {page.relative_to(ROOT)}")
