// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// How a tour reads over its graph in the 3D drawing: thick, on top, outlined in white so crossings read, an arrowhead
// at the middle of each edge in the tour's direction, curved apart where two shown tours share an edge; the graph's
// edges fade under the tours, and a tour whose legend entry is hovered or focused stands out, the others fading.
// Needs viewer-settings.js loaded first; works on a drawing made by instance-drawing.js.

// The scene's draw order, by each object's renderOrder: the graph's edges first (the 3D build gives them 10), then
// each tour edge's outline and the edge itself, in the order of the tours and of their edges, a later edge over an
// earlier one; the tour that stands out over the rest; the cities last, over every tour.
var tourLayerFirst = 100;
var cityLayer = 1e7;

// `colour`, a #rrggbb, with `share` of white mixed in: 0 keeps it, 1 is white. Opaque either way, so a faded tour
// keeps its place in the draw order (the 3D build draws transparent objects after every opaque one).
function mixWithWhite(colour, share) {
    var channels = [1, 3, 5].map(function (start) {
        var channel = parseInt(colour.slice(start, start + 2), 16);
        return Math.round(channel + (255 - channel) * share).toString(16).padStart(2, "0");
    });
    return "#" + channels.join("");
}

// The links that draw `tours`, {order, colour}, over `nodes`, the drawing's cities: each edge in the order of its
// tour as two links, its outline then itself, from the city before to the city after so its arrowhead points the
// tour's way. Where several shown tours share an edge, each curves to its own side. Drawn only, no force reads them,
// so their ends are the nodes themselves: the 3D build places a link by its ends' positions.
function tourLinks(tours, nodes) {
    var space = viewerSettings.space;
    var sharing = {};
    var pairOf = function (a, b) { return Math.min(a, b) + " " + Math.max(a, b); };
    tours.forEach(function (tour, index) {
        tour.order.forEach(function (city, position) {
            var pair = pairOf(city, tour.order[(position + 1) % tour.order.length]);
            sharing[pair] = sharing[pair] || [];
            if (sharing[pair].indexOf(index) === -1) {
                sharing[pair].push(index);
            }
        });
    });
    var links = [];
    var layer = tourLayerFirst;
    tours.forEach(function (tour, index) {
        tour.order.forEach(function (city, position) {
            var next = tour.order[(position + 1) % tour.order.length];
            var together = sharing[pairOf(city, next)];
            // A rotation by the tour's rank among those sharing the edge; half a turn more when it runs the other
            // way, since the curve is drawn from its start to its end.
            var shape = {
                source: nodes[city], target: nodes[next], tourIndex: index,
                curvature: together.length > 1 ? space.tourCurvature : 0,
                curveRotation: 2 * Math.PI * together.indexOf(index) / together.length + (city > next ? Math.PI : 0)
            };
            links.push(Object.assign({ kind: "tour-outline", width: space.tourEdgeWidth + 2 * space.tourOutlineWidth, layer: layer++ }, shape));
            links.push(Object.assign({ kind: "tour", width: space.tourEdgeWidth, layer: layer++ }, shape));
        });
    });
    return links;
}

// Colours the links of `drawing` for what it shows: the graph's edges fainter while a tour is shown; each tour in
// its colour, faded while another stands out; every outline white. Then has the 3D build draw them again.
function colourTours(drawing) {
    var colours = viewerSettings.colours;
    var highlighted = drawing.highlightedTour;
    drawing.forceGraph.graphData().links.forEach(function (link) {
        if (link.kind === "every-edge") {
            link.colour = drawing.tours.length > 0 ? colours.graphEdgeUnderTours : colours.graphEdge;
        } else if (link.kind === "tour-outline") {
            link.colour = colours.tourOutline;
        } else if (link.kind === "tour") {
            var colour = drawing.tours[link.tourIndex].colour;
            link.colour = highlighted === null || highlighted === link.tourIndex ? colour : mixWithWhite(colour, viewerSettings.fadedTourWhite);
        }
    });
    drawing.forceGraph.linkColor(drawing.forceGraph.linkColor()).linkDirectionalArrowColor(drawing.forceGraph.linkDirectionalArrowColor());
    drawing.labels.rings.forEach(function (ring) {
        ring.element.classList.toggle("faded", highlighted !== null && highlighted !== ring.tourIndex);
    });
}

// Has the tour `index` of `drawing` stand out and the others fade, or none for null: its legend entry hovered or focused.
function highlightTour(drawing, index) {
    drawing.highlightedTour = index;
    colourTours(drawing);
}

// Sets the 3D build up to draw tours so: the curves and the arrowheads read from each link, at its middle.
function styleTours(forceGraph) {
    forceGraph.linkCurvature(function (link) { return link.curvature || 0; })
        .linkCurveRotation(function (link) { return link.curveRotation || 0; })
        .linkDirectionalArrowLength(function (link) { return link.kind === "tour" ? viewerSettings.space.tourArrowLength : 0; })
        .linkDirectionalArrowColor(function (link) { return link.colour; })
        .linkDirectionalArrowRelPos(0.5);
}

// Puts the tours of `drawing` on top, in their order, every frame, the objects the 3D build may have made anew
// included: each edge without depth, so nothing in front hides it, and the cities over them. The build keeps a
// link's objects as __lineObj and __arrowObj and a city's as __threeObj, in the version vendored in third-party/.
function layerTours(drawing) {
    var links = drawing.forceGraph.graphData().links;
    links.forEach(function (link) {
        if (link.kind !== "tour" && link.kind !== "tour-outline") {
            return;
        }
        var layer = link.layer + (link.tourIndex === drawing.highlightedTour ? links.length : 0);
        [link.__lineObj, link.__arrowObj].forEach(function (object) {
            if (object) {
                object.renderOrder = object === link.__arrowObj ? layer + 0.5 : layer;
                object.material.depthTest = false;
                object.material.depthWrite = false;
            }
        });
    });
    drawing.nodes.forEach(function (node) {
        if (node.__threeObj) {
            node.__threeObj.renderOrder = cityLayer;
        }
    });
}
