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
        city: "#2b2b2b",
        problem: "#b03a2e",
        // The whole graph's edges and weights, drawn under and among the tours.
        graphEdge: "#d9d3c7",
        weightLabel: "#7a7264",
        // The weight matrix, from the lightest at weight 0 to the darkest at the largest weight.
        matrixLow: "#f7fbff",
        matrixHigh: "#08306b"
    },
    // Up to this many cities, the drawing shows every edge with its weight and every city's
    // number; beyond it, a heat map of the weights takes their place beside the drawing.
    wholeGraphMaxVertexCount: 15,
    // The page's own server, solver-bridge/serve-page.js: the port it listens on, on 127.0.0.1 only
    // (8788 and 8789 are taken by local apps), and the largest .tsp it accepts to translate.
    server: {
        port: 8796,
        largestTranslationBytes: 20 * 1024 * 1024
    },
    weightLabelSize: 10,
    vertexNumberSize: 14,
    vertexNumberOffset: 7,
    // One colour per tour, given in turn, then again from the start: Okabe and Ito's
    // colour-blind-safe palette, without its yellow, which is too pale on this background.
    tourPalette: ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000"],
    // Below 1, so where two tours share an edge both stay readable.
    tourOpacity: 0.75,
    // The drawing, in SVG pixels: cities are scaled into the width and height
    // minus the margin on each side, keeping the instance's proportions.
    drawingWidth: 900,
    drawingHeight: 640,
    drawingMargin: 28,
    cityRadius: 4,
    tourStartRingRadius: 8,
    tourEdgeWidth: 2
};
