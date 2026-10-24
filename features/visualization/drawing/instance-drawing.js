// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Draws an instance in 3D, whatever its storage: its cities placed from the weights, its connections, every tour in its colour.
// Needs viewer-settings.js, graph-weights.js, city-placement.js, third-party/'s 3d-force-graph, force-layout.js,
// drawing-labels.js, blender-navigation.js and axis-gizmo.js loaded first.

// The placement of `graph` scaled into the scene, {positions, unitsPerWeight}: the cities placed from its weights
// (city-placement.js), centred, and scaled uniformly so the farthest is viewerSettings.space.layoutRadius from the middle.
//   positions: where each city stands at rest, {x, y, z} in the scene's units; x and y are the plane's two axes
//   unitsPerWeight: that one scale, the length of a unit of weight, since the placement is in weight units
function placementInSpace(graph) {
    var placed = placeCities(graph);
    var middle = [0, 1, 2].map(function (axis) {
        return placed.reduce(function (sum, point) { return sum + point[axis]; }, 0) / placed.length;
    });
    var farthest = Math.max.apply(null, placed.map(function (point) {
        return Math.hypot(point[0] - middle[0], point[1] - middle[1], point[2] - middle[2]);
    })) || 1;
    var scale = viewerSettings.space.layoutRadius / farthest;
    var positions = placed.map(function (point) {
        return { x: (point[0] - middle[0]) * scale, y: (point[1] - middle[1]) * scale, z: (point[2] - middle[2]) * scale };
    });
    return { positions: positions, unitsPerWeight: scale };
}

// Every drawing made, found again from its element: {element, graph, nodes, springs, tours, forceGraph, labels, gizmo}.
var drawingsByElement = new WeakMap();

// The drawing made in `element`, or undefined.
function drawingOf(element) {
    return drawingsByElement.get(element);
}

// The links that draw `tours`, {order, colour}: one per edge of each, in the order of the tour, a little
// transparent so where two tours share an edge both stay readable. They pull nothing: their spring strength is 0.
function tourLinks(tours) {
    var links = [];
    tours.forEach(function (tour) {
        var colour = transparentColour(tour.colour, viewerSettings.tourOpacity);
        tour.order.forEach(function (city, position) {
            links.push({
                source: city, target: tour.order[(position + 1) % tour.order.length], kind: "tour",
                springStrength: 0, rest: 0, shown: true, colour: colour, width: viewerSettings.space.tourEdgeWidth
            });
        });
    });
    return links;
}

// `colour`, a #rrggbb, as an rgba() of `opacity`: the 3D build reads a link's opacity from its colour.
function transparentColour(colour, opacity) {
    var channels = [1, 3, 5].map(function (start) { return parseInt(colour.slice(start, start + 2), 16); });
    return "rgba(" + channels.join(", ") + ", " + opacity + ")";
}

// Draws `tours` over the cities of `drawing`, replacing the ones it showed, and their start rings.
function showTours(drawing, tours) {
    drawing.tours = tours;
    drawing.forceGraph.graphData({ nodes: drawing.nodes, links: drawing.springs.concat(tourLinks(tours)) });
    buildLabels(drawing);
}

// Shows `drawing` from the front the first time it has both its size and its cities drawn.
function frameFirstView(drawing) {
    if (!drawing.framed && drawing.element.querySelector(".drawing-scene").clientWidth > 0 && drawing.forceGraph.getGraphBbox() !== null) {
        drawing.framed = true;
        lookFromFront(drawing);
    }
}

// Keeps the scene of `drawing` the size of its element, and its rendering paused while it is out of view:
// every panel has its own scene, and one drawn off screen costs as much as one on screen.
function fitDrawingToElement(drawing) {
    var scene = drawing.element.querySelector(".drawing-scene");
    new ResizeObserver(function () {
        drawing.forceGraph.width(scene.clientWidth).height(scene.clientHeight);
        // The 3D build applies a new size at its next update; the camera is framed after it.
        window.requestAnimationFrame(function () { frameFirstView(drawing); });
    }).observe(scene);
    new IntersectionObserver(function (entries) {
        drawing.visible = entries[entries.length - 1].isIntersecting;
        drawing.forceGraph[drawing.visible ? "resumeAnimation" : "pauseAnimation"]();
        if (drawing.visible) {
            followEveryFrame(drawing);
        }
    }).observe(scene);
}

// Moves the labels and the axis gizmo of `drawing` with its cities and its camera, once a frame, while it is in view.
function followEveryFrame(drawing) {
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
        drawAxisGizmo(drawing);
        window.requestAnimationFrame(frame);
    };
    window.requestAnimationFrame(frame);
}

// Draws `graph` in 3D into `element`, a .drawing holding a .drawing-scene and a .drawing-labels, the same for every graph:
//   the cities, spheres placed from the weights, their numbers from 1 up to numbersMaxVertexCount, beyond under the pointer
//   its connections, faint, while it has at most connectionsMaxVertexCount cities; their weights up to weightLabelsMaxVertexCount
//   no tour yet: showTours adds them
// The springs of force-layout.js keep the distances while a city is dragged. Returns the drawing.
function createInstanceDrawing(element, graph) {
    var placement = placementInSpace(graph);
    var colours = viewerSettings.colours;
    var drawing = {
        element: element,
        graph: graph,
        nodes: placement.positions.map(function (position, city) {
            return { id: city, x: position.x, y: position.y, z: position.z, placed: position };
        }),
        springs: springLinks(graph, placement.unitsPerWeight),
        tours: [],
        visible: false
    };
    var connectionsShown = graph.vertexCount <= viewerSettings.connectionsMaxVertexCount;
    drawing.springs.forEach(function (link) {
        link.shown = connectionsShown && link.kind === "every-edge";
        link.colour = colours.graphEdge;
    });
    drawing.forceGraph = new ForceGraph3D(element.querySelector(".drawing-scene"), { controlType: "orbit" })
        .backgroundColor(colours.background)
        .showNavInfo(false)
        .nodeRelSize(viewerSettings.space.cityRadius)
        .nodeVal(1)
        .nodeColor(function (node) { return node === drawing.selected ? colours.selectedCity : colours.city; })
        .nodeOpacity(1)
        .nodeResolution(12)
        .nodeLabel(function (node) { return "city " + (node.id + 1); })
        .linkVisibility(function (link) { return link.shown; })
        .linkColor(function (link) { return link.colour; })
        .linkOpacity(1)
        .linkWidth(function (link) { return link.width || 0; })
        // The engine stops before it moves the cities to their places for that frame: framed at the next.
        .onEngineStop(function () { window.requestAnimationFrame(function () { frameFirstView(drawing); }); });
    configureSprings(drawing);
    wireBlenderNavigation(drawing);
    buildAxisGizmo(drawing);
    drawingsByElement.set(element, drawing);
    showTours(drawing, []);
    fitDrawingToElement(drawing);
    return drawing;
}

// Puts every city of `drawing` back at its placement, and the camera back to its first view.
function resetDrawing(drawing) {
    resetToPlacement(drawing);
    lookFromFront(drawing);
}
