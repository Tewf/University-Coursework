// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The labels over a 3D drawing, facing the viewer whatever the camera: each city's number, each shown connection's
// weight, and a ring around each tour's start city. Plain HTML over the scene, moved every frame.
// Needs viewer-settings.js and graph-weights.js loaded first; works on a drawing made by instance-drawing.js.

// A new element of class `className` holding `text`, `size` CSS pixels high, appended to `parent`.
function makeLabel(parent, className, text, size) {
    var label = document.createElement("span");
    label.className = className;
    label.textContent = text;
    label.style.fontSize = size + "px";
    parent.appendChild(label);
    return label;
}

// The node at one end of `link`: an index until the 3D build has read the link, the node itself after.
function linkEnd(drawing, end) {
    return typeof end === "object" ? end : drawing.nodes[end];
}

// Builds the labels of `drawing` into its .drawing-labels, replacing what was there:
//   each city's number, from 1 as in the files, up to numbersMaxVertexCount cities
//   each shown connection's weight at its middle, up to weightLabelsMaxVertexCount cities
//   a ring around each tour's start city, in the tour's colour
function buildLabels(drawing) {
    var layer = drawing.element.querySelector(".drawing-labels");
    var graph = drawing.graph;
    layer.replaceChildren();
    drawing.labels = { numbers: [], weights: [], rings: [] };
    if (graph.vertexCount <= viewerSettings.numbersMaxVertexCount) {
        drawing.nodes.forEach(function (node) {
            drawing.labels.numbers.push(makeLabel(layer, "vertex-number", node.id + 1, viewerSettings.vertexNumberSize));
        });
    }
    if (graph.vertexCount <= viewerSettings.weightLabelsMaxVertexCount) {
        drawing.springs.filter(function (link) { return link.shown; }).forEach(function (link) {
            var weight = weightBetween(graph, linkEnd(drawing, link.source).id, linkEnd(drawing, link.target).id);
            drawing.labels.weights.push({ element: makeLabel(layer, "weight-label", weight, viewerSettings.weightLabelSize), link: link });
        });
    }
    drawing.tours.forEach(function (tour) {
        var ring = makeLabel(layer, "tour-start", "", 0);
        ring.style.borderColor = tour.colour;
        ring.style.width = ring.style.height = 2 * viewerSettings.tourStartRingRadius + "px";
        drawing.labels.rings.push({ element: ring, city: tour.order[0] });
    });
    placeLabels(drawing);
}

// Where the scene point `point`, {x, y, z}, shows on the drawing, in CSS pixels; null when it is behind the camera.
function onScreen(drawing, point) {
    var view = drawing.forceGraph.camera().matrixWorldInverse.elements;
    var depth = view[2] * point.x + view[6] * point.y + view[10] * point.z + view[14];
    return depth < 0 ? drawing.forceGraph.graph2ScreenCoords(point.x, point.y, point.z) : null;
}

// Shows `label` at `at`, moved by (`right`, `down`) pixels, or hides it where `at` is null.
function moveLabel(label, at, right, down) {
    label.hidden = at === null;
    if (at !== null) {
        label.style.left = at.x + right + "px";
        label.style.top = at.y + down + "px";
    }
}

// Puts every label of `drawing` where its city or connection shows now.
function placeLabels(drawing) {
    var offset = viewerSettings.vertexNumberOffset;
    drawing.labels.numbers.forEach(function (label, city) {
        moveLabel(label, onScreen(drawing, drawing.nodes[city]), offset, -offset);
    });
    drawing.labels.weights.forEach(function (weight) {
        var a = linkEnd(drawing, weight.link.source);
        var b = linkEnd(drawing, weight.link.target);
        moveLabel(weight.element, onScreen(drawing, { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, z: (a.z + b.z) / 2 }), 0, 0);
    });
    drawing.labels.rings.forEach(function (ring) {
        moveLabel(ring.element, onScreen(drawing, drawing.nodes[ring.city]), 0, 0);
    });
}

// Moves the labels of `drawing` with its cities and its camera, once a frame, as long as it is in view.
function followWithLabels(drawing) {
    if (drawing.following) {
        return;
    }
    drawing.following = true;
    var frame = function () {
        if (!drawing.visible) {
            drawing.following = false;
            return;
        }
        placeLabels(drawing);
        window.requestAnimationFrame(frame);
    };
    window.requestAnimationFrame(frame);
}
