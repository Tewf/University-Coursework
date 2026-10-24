// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The page's tunables in one place: colours by kind, the drawing's size, margins and strokes.

// The university's colours, read on 2026-10-24 from its own files: navy and orange are the two fills
// of the colour logo on univ-grenoble-alpes.fr, cyan the colour of the site's header and menus.
// Contrast on white (WCAG 2.2): navy 13.31:1, orange 3.80:1, cyan 3.67:1. So navy carries text;
// orange and cyan, under the 4.5:1 small text needs, carry marks, lines and borders (3:1, WCAG 1.4.11).
var universityColours = { navy: "#2a2e46", orange: "#e84e0f", cyan: "#0091b5" };

// Every value here is PROVISIONAL: chosen by eye, to be changed freely.
var viewerSettings = {
    // One colour per kind of thing on the page; viewer.js hands them to
    // page.css as the CSS variables --colour-<kind>. Ratios are against the white background.
    colours: {
        background: "#ffffff",
        text: universityColours.navy,
        // The + and x buttons and the translated mark; their glyph is onAccent, white on orange 3.80:1,
        // enough for the bold 19 px glyph, which counts as large text (3:1).
        accent: universityColours.orange,
        onAccent: "#ffffff",
        // The second accent: the line under the bar, and the keyboard focus ring.
        secondAccent: universityColours.cyan,
        frame: "#8b8fa3", // 3.20:1
        // Under the pointer or the keyboard focus, in a list: navy text 11.47:1 on it, weight labels 5.25:1.
        highlight: "#eceef3",
        city: universityColours.navy,
        // The city selected by a click, the one numpad "." frames, as Blender marks a selection: orange, 3.80:1.
        selectedCity: universityColours.orange,
        problem: "#a8380a", // a darker orange, for text: 6.49:1
        // The whole graph's edges, faint on purpose (1.41:1): the weights they carry are in the labels. Fainter
        // still while a tour is shown (1.21:1), so the tour is what one sees; still there, as the connections.
        graphEdge: "#d7d9e2",
        graphEdgeUnderTours: "#e6e8ee",
        // The outline around each tour edge, the background's white, so where edges cross, the later one reads whole.
        tourOutline: "#ffffff",
        weightLabel: "#5d6178", // 6.09:1
        // The weight matrix, one hue: white at weight 0 to the university's cyan at the
        // largest weight. Navy read as black over a whole matrix; cyan stays a colour.
        matrixLow: "#ffffff",
        matrixHigh: universityColours.cyan,
        // A missing edge in the matrix: a neutral grey, outside the white-to-cyan scale (3.36:1 on white).
        matrixMissing: "#8c8c8c"
    },
    // How much of the graph the drawing shows, by its number of cities; the matrix beside it shows every weight, always.
    // Up to connectionsMaxVertexCount, every edge, faint; up to weightLabelsMaxVertexCount, each edge's weight too;
    // up to numbersMaxVertexCount, every city's number, which beyond that shows under the pointer.
    connectionsMaxVertexCount: 60,
    // The springs that keep the distances while a city is dragged, drawing/force-layout.js. A spring joins every two
    // cities up to everyEdgeMaxVertexCount; a stiffer one joins each city to its nearestCount nearest by weight,
    // alone beyond; every link is solved nearestIterations times a tick. While a city is held the simulation stays
    // at its hottest, d3-force-3d's alpha 1: measured in 2D, the others follow about twice as far as at d3's 0.3.
    // Once the city is let go, nothing pulls the layout back: the simulation cools by alphaDecay a tick and stops
    // below stopBelowAlpha, d3's own alphaDecay and alphaMin, in about 5 s, leaving the new shape where it settled.
    springs: {
        everyEdgeMaxVertexCount: 150,
        nearestCount: 8,
        nearestIterations: 8,
        alphaDecay: 0.0228,
        stopBelowAlpha: 0.001
    },
    weightLabelsMaxVertexCount: 15,
    numbersMaxVertexCount: 100,
    // The page's own server, solver-bridge/serve-page.js: the port it listens on, on 127.0.0.1 only
    // (8788 and 8789 are taken by local apps), and the largest .tsp it accepts to translate.
    // solveTimeLimitSeconds: how long a solve from the page may run before the server kills the solver.
    server: {
        port: 8796,
        largestTranslationBytes: 20 * 1024 * 1024,
        solveTimeLimitSeconds: 60
    },
    // The labels over the drawing, in CSS pixels, facing the viewer whatever the camera: a weight, a city's number
    // and how far up and right of its city it sits.
    weightLabelSize: 10,
    vertexNumberSize: 13,
    vertexNumberOffset: 6,
    // One colour per tour, given in turn, then again from the start: the university's three, then four
    // chosen so that the closest two of all seven stay 20 apart (CIE76 delta E) in normal, deuteranopic and
    // protanopic vision. On white: orange 3.80, cyan 3.67, navy 13.31, violet 7.64, magenta 5.49,
    // dark red 10.01, royal blue 6.78, each above the 3:1 a line needs.
    tourPalette: [universityColours.orange, universityColours.cyan, universityColours.navy,
        "#6a3d9a", "#c51b7d", "#8b0000", "#1f4fd1"],
    // How much white a tour mixes in while another stands out, its legend entry hovered or focused: 0 to 1.
    fadedTourWhite: 0.8,
    // The drawing in 3D, in the scene's own units: the placement is scaled so its farthest city is layoutRadius
    // from its middle; a city is a sphere cityRadius wide; a tour a tube tourEdgeWidth thick in an outline
    // tourOutlineWidth wide on each side, an arrowhead tourArrowLength long at each edge's middle, and, where two
    // shown tours share an edge, a curve of tourCurvature (1: a half circle). framePadding: the CSS pixels left
    // around the cities when the camera frames them all.
    space: {
        layoutRadius: 100,
        cityRadius: 1,
        tourEdgeWidth: 0.9,
        tourOutlineWidth: 0.3,
        tourArrowLength: 4,
        tourCurvature: 0.15,
        framePadding: 24
    },
    // The ring around a tour's start city, in CSS pixels, drawn over the drawing.
    tourStartRingRadius: 8,
    // The view's navigation, as in Blender, drawing/blender-navigation.js: how long a change of view takes, in ms;
    // the field of view, in degrees, that stands for orthographic; how much a pixel of Ctrl + middle drag zooms;
    // and how many scene units around the selected city numpad "." frames.
    navigation: {
        viewTransition: 300,
        orthographicFieldOfView: 1,
        zoomPerPixel: 0.01,
        selectedFrameRadius: 20
    },
    // The axis gizmo, drawing/axis-gizmo.js, in CSS pixels, and Blender's red, green and blue for X, Y and Z,
    // darkened to 5.01, 4.94 and 5.14:1 on white, so the white letters on them read too (Blender's green is 1.70:1).
    gizmo: {
        axisLength: 22,
        endRadius: 8,
        colours: { x: "#d22d3f", y: "#3f7f0b", z: "#1f6bd1" }
    }
};
