# 0005: The page carries its own guide

**Decision:** the visualization page's user guide is one dialog written in `index.html`, opened from the bar, the empty page and each drawing's "?", and the drawing's own list of controls moves into it.

**Status:** proposed, 2026-11-09. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** no proposal.

## Context

Whoever opens the page, the jury at the defence or a partner, meets a 3D drawing, a matrix and three ways to add a
tour, with nothing that says how to start. Until now the only help was each drawing's "?", a list of
the mouse and the keys. How to open several instances, where a tour goes, what its name should be and what the matrix
shows were told in `features/visualization/README.md` only, which a user of the page does not open.

## Decision

One guide, a modal dialog in `index.html`, so it works opened from the file as from the server. Its five parts come in
the order a first use needs them:

1. open instances, several at once;
2. add tours, with the recommended place and name;
3. read the drawing;
4. move with the mouse and the keys;
5. read the distance matrix.

The bar's "Guide" and the empty page's link open it at its top; a drawing's "?" opens it at part 4. That list of
controls, which was in every panel, now exists only there.

## Options

| Option | Consequences | Outcome |
|---|---|---|
| one dialog in the page, opened at the right part from three places | read beside the work, panels kept under it; the controls written once in the page | chosen |
| a section of the folder's README only | nothing new in the page; the user still meets the page with no help | rejected: the reader is the page's user, who does not open the README |
| the drawing's "?" list kept, and a guide added beside it | help at the drawing itself; the controls written twice in the page, and one copy drifts | rejected: one place per fact |
| a second page, `guide.html` | its own address; leaving the page loses the open panels, opened from the file | rejected: the guide is read while using the page |

## Consequences

- Good: the defence's demonstration can start from the guide, and the tour naming the server suggests is explained where it is shown.
- Bad: the drawing's "?" no longer shows its list in place; one click opens the guide, over the drawing.
- Bad: the controls are now told twice in the folder, to the user in the guide and to the developer in `drawing/README.md`.
- To keep it true: a control added to `drawing/blender-navigation.js`, or a way to add a tour, gets its line in the guide in the same commit.

## See also

[decisions/](README.md); [0002](0002-the-visualization-page-is-a-handed-in-extra.md), which makes the page a handed-in extra;
[features/visualization/](../features/visualization/README.md).

Generated with Claude Code (Anthropic) on 2026-11-09. DALIA D3, see the report.
