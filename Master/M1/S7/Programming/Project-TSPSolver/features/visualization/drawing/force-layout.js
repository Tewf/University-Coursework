// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Keeps the cities' distances while one is dragged: springs from the weights, ticked by d3-force, every tick drawn.
// Needs viewer-settings.js, graph-weights.js, drawing-navigation.js, instance-drawing.js and third-party/'s four scripts loaded first.
//
// A spring per edge, its rest length the weight at the placement's own scale: Kamada and Kawai's springs (Information
// Processing Letters 31(1), 1989), started from the classical MDS placement as Gansner, Koren and North start their
// stress majorization (Graph Drawing 2004). d3-force's link force moves the cities. At d3's own settings it kept the
// distances, correlation 0.98 held and 1.00 released, but the others followed a 300 px drag by 6 to 40% in 2 s; so
// each city's nearest springs are stiffer and the simulation hotter while a city is held. Once the city is let go,
// a pull towards the placement brings the layout back, as Obsidian's centre force does (viewerSettings.springs).

// Per graph, once a city has been pressed: {nodes, simulation}, the nodes being where the cities are drawn,
// {x, y} in drawing units. Kept by graph, so a panel closed and opened again finds its cities where they were left.
var forceLayouts = new WeakMap();

// Where each city of `graph` is drawn now: where the springs have moved it, or else at the placement.
function cityPositions(graph) {
    var layout = forceLayouts.get(graph);
    return layout !== undefined ? layout.nodes : placementInDrawing(graph).positions;
}

// The links along every edge of `graph`, {source, target} by city index; none where the weight is null.
function everyEdgeLinks(graph) {
    var links = [];
    for (var first = 1; first < graph.vertexCount; first++) {
        for (var second = 0; second < first; second++) {
            if (weightBetween(graph, first, second) !== null) {
                links.push({ source: first, target: second });
            }
        }
    }
    return links;
}

// The links from each city of `graph` to its `count` nearest by weight, each pair once.
function nearestLinks(graph, count) {
    var linked = {};
    var links = [];
    for (var city = 0; city < graph.vertexCount; city++) {
        // The nearest found so far, by increasing weight, at most `count`.
        var nearest = [];
        for (var other = 0; other < graph.vertexCount; other++) {
            var weight = other === city ? null : weightBetween(graph, city, other);
            if (weight === null || (nearest.length === count && weight >= nearest[count - 1].weight)) {
                continue;
            }
            var at = nearest.length;
            while (at > 0 && nearest[at - 1].weight > weight) {
                at--;
            }
            nearest.splice(at, 0, { city: other, weight: weight });
            nearest.length = Math.min(nearest.length, count);
        }
        nearest.forEach(function (near) {
            var pair = Math.min(city, near.city) + " " + Math.max(city, near.city);
            if (!linked[pair]) {
                linked[pair] = true;
                links.push({ source: city, target: near.city });
            }
        });
    }
    return links;
}

// The springs of `graph`, stopped, its cities at the placement: a stiff spring from each city to its nearest,
// and, up to everyEdgeMaxVertexCount cities, a spring along every edge, each at d3's default strength;
// and the pull of each city towards its placed position (d3's positioning forces), off until a city is let go.
function startForceLayout(graph) {
    var settings = viewerSettings.springs;
    var placement = placementInDrawing(graph);
    var restLength = function (link) {
        return weightBetween(graph, link.source.index, link.target.index) * placement.pixelsPerWeight;
    };
    var nodes = placement.positions.map(function (position) { return { x: position.x, y: position.y }; });
    var simulation = d3.forceSimulation(nodes).stop()
        .force("nearest", d3.forceLink(nearestLinks(graph, settings.nearestCount)).distance(restLength)
            .iterations(settings.nearestIterations));
    if (graph.vertexCount <= settings.everyEdgeMaxVertexCount) {
        simulation.force("every-edge", d3.forceLink(everyEdgeLinks(graph)).distance(restLength));
    }
    simulation.force("placed-across", d3.forceX(function (node) { return placement.positions[node.index].x; }).strength(0))
        .force("placed-up", d3.forceY(function (node) { return placement.positions[node.index].y; }).strength(0));
    var layout = { nodes: nodes, simulation: simulation };
    forceLayouts.set(graph, layout);
    return layout;
}

// Sets how hard every city of `layout` is pulled towards its placed position: 0 for not at all.
function pullTowardsPlacement(layout, strength) {
    layout.simulation.force("placed-across").strength(strength);
    layout.simulation.force("placed-up").strength(strength);
}

// Holds `city` of `graph` at `point`, {x, y} in drawing units: the springs, hot, pull the others after it,
// nothing holding them back, and `onTick()` shows each tick.
function holdCity(graph, city, point, onTick) {
    var layout = forceLayouts.get(graph) || startForceLayout(graph);
    var heat = viewerSettings.springs.heldAlphaTarget;
    pullTowardsPlacement(layout, 0);
    layout.nodes[city].fx = point.x;
    layout.nodes[city].fy = point.y;
    layout.simulation.on("tick", onTick).alpha(Math.max(heat, layout.simulation.alpha())).alphaTarget(heat).restart();
}

// Moves the held `city` of `graph` to `point`; the next tick draws it there.
function moveHeldCity(graph, city, point) {
    var node = forceLayouts.get(graph).nodes[city];
    node.fx = point.x;
    node.fy = point.y;
}

// Lets `city` of `graph` go, free among the others, as in Obsidian's graph view: the springs pull it back among
// them, the layout drifts back towards its placement, and the simulation cools and stops by itself, in about 5 s.
function releaseCity(graph, city) {
    var layout = forceLayouts.get(graph);
    layout.nodes[city].fx = null;
    layout.nodes[city].fy = null;
    pullTowardsPlacement(layout, viewerSettings.springs.releasedPull);
    layout.simulation.alphaTarget(0);
}

// Stops the springs of `graph` and forgets where they moved its cities, which are drawn at the placement again.
function resetForceLayout(graph) {
    var layout = forceLayouts.get(graph);
    if (layout !== undefined) {
        layout.simulation.stop();
        forceLayouts.delete(graph);
    }
}

// Wires `svgElement`, which draws `graph`: a city pressed follows the pointer until released, the others pulled
// after it by the springs; `onTick()` shows each tick. The background is drawing-navigation.js's.
function wireCityDragging(svgElement, graph, onTick) {
    var held = null;
    svgElement.addEventListener("pointerdown", function (event) {
        var city = event.target.closest("[data-city]");
        // One city at a time: a second finger on another city is ignored while one is held.
        if (city === null || held !== null) {
            return;
        }
        held = Number(city.dataset.city);
        holdCity(graph, held, pointerInDrawing(svgElement, graph, event), onTick);
        svgElement.setPointerCapture(event.pointerId);
        event.preventDefault();
    });
    svgElement.addEventListener("pointermove", function (event) {
        if (held !== null) {
            moveHeldCity(graph, held, pointerInDrawing(svgElement, graph, event));
        }
    });
    ["pointerup", "pointercancel"].forEach(function (name) {
        svgElement.addEventListener(name, function () {
            if (held !== null) {
                releaseCity(graph, held);
                held = null;
            }
        });
    });
}
