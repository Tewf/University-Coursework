// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The page's tunables in one place: colours by kind, the drawing's size, margins and strokes.

// Every value here is PROVISIONAL: chosen by eye, to be changed freely.
var viewerSettings = {
    // One colour per kind of thing on the page; viewer.js hands them to
    // page.css as the CSS variables --colour-<kind>.
    colours: {
        background: "#fbfaf7",
        text: "#1f2933",
        frame: "#d5d0c4",
        city: "#1f4e79",
        startCity: "#c0392b",
        tourEdge: "#2e8b57",
        problem: "#b03a2e"
    },
    // The drawing, in SVG pixels: cities are scaled into the width and height
    // minus the margin on each side, keeping the instance's proportions.
    drawingWidth: 900,
    drawingHeight: 640,
    drawingMargin: 28,
    cityRadius: 4,
    startCityRadius: 7,
    tourEdgeWidth: 1.6
};
