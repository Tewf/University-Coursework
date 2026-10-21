# site/

The shared chrome for the GitHub Pages site. Pages hold their own content; this
folder holds everything they would otherwise repeat.

| File | Is |
|---|---|
| [manifest.json](manifest.json) | the list of pages, and the only source of the breadcrumb |
| [nav.js](nav.js) | builds the header, breadcrumb and footer from that list |
| [map.js](map.js) | draws that list as a tree, the current page marked, into a page's `<div class="site-map" data-map></div>`; under 600px it writes the same tree as a nested list of links instead of the SVG |
| [style.css](style.css) | the whole visual design |
| [chart.js](chart.js) | draws results from the data files that produced them |
| [replay.js](replay.js) | replays a recorded Battleship game |
| favicon.svg · og.png | the tab icon and the social preview |
| fonts/ | Source Sans 3 (variable woff2, upright and italic) and its OFL licence, served by both the pages and the books |

## Adding a page

Three edits, and the page is broken in a quiet way if any is missed.

**1. Write `index.html` with the right `data-base`.** It is the number of
`../` needed to climb back to the repository root, and every link to `site/`
goes through it:

```html
<body data-base="../../../../">          <!-- Master/M1/S7/Programming/ -->
<link rel="stylesheet" href="../../../../site/style.css">
```

`nav.js` uses it instead of guessing from the URL, so the site still works
served from a different prefix.

Load both scripts as modules, and put the map's mount point after the hero:

```html
  <div class="site-map" data-map></div>       <!-- the current branch -->
<script type="module" src="../../../../site/nav.js"></script>
<script type="module" src="../../../../site/map.js"></script>
```

`data-map` alone draws the page's branch (ancestors, siblings, children);
`data-map="all"` draws every page, which only the root wants. `map.js` imports
`nav.js`, so the manifest is fetched once; a page that forgets `map.js` simply
has no map, and a page that loads `nav.js` as a plain script loses the header.

**2. Add the page to [manifest.json](manifest.json).**

```json
{ "path": "Master/M1/S7/Programming/", "title": "Programming: Python and C++", "short": "Programming" }
```

`path` is relative to the root and ends with `/`. `short` is the breadcrumb
label. The breadcrumb is every manifest entry whose `path` is a prefix of the
current one, shortest first, so a page missing from the list does not merely
lose its own crumb: **it renders its parent as the current page**, and points
"Source on GitHub" at the parent's folder. Directories with no page of their
own are simply absent, which is why `Bachelor/L3/` and `Master/M1/` never
appear. A page kept out of the manifest on purpose can still end the breadcrumb
on itself: `<body data-crumb="Explained books">` appends that label as the
current crumb after its deepest listed ancestor.

**3. Add the page to [.gitattributes](../.gitattributes).**

```
Master/M1/*/*/index.html                         linguist-documentation=true
```

Without it the page counts as HTML in GitHub's language bar. That bar once read
99% HTML because the Quarto renders drowned out the code that produced them;
every page here is excluded so it measures the coursework instead.

## Checking it

Serve the repository root and open the page, rather than opening the file
directly, because `nav.js` fetches the manifest and `file://` refuses it:

```bash
python3 -m http.server 8000
```

The header should end on the page you are looking at, and "Source on GitHub"
should point at that page's own folder.
