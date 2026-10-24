// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Keeps the cities' distances while one is dragged: springs from the weights, run by the 3D build's engine, d3-force-3d.
// Needs viewer-settings.js and graph-weights.js loaded first; works on a drawing made by instance-drawing.js.
//
// A spring per edge, its rest length the weight at the placement's own scale: Kamada and Kawai's springs (Information
// Processing Letters 31(1), 1989), started from the classical MDS placement as Gansner, Koren and North start their
// stress majorization (Graph Drawing 2004). The engine's link force moves the cities. Measured in 2D with d3-force,
// at d3's own settings the others followed a 300 px drag by 6 to 40% in 2 s; so each city's nearest springs are
// added and the simulation runs hotter while a city is held. Once the city is let go, a pull towards the placement
// brings the layout back, as Obsidian's centre force does (viewerSettings.springs).

// Alpha never exceeds 1: with a minimum above it, the engine stops at its next frame, after drawing the cities where they are.
var frozenAlphaMin = 1.01;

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

// Gives each link of `links` its `kind`, its rest length, the weight times `unitsPerWeight`, and d3's default
// strength within its kind: 1 over the smaller number of links of that kind at either end.
function asSprings(links, kind, graph, unitsPerWeight) {
    var counts = new Array(graph.vertexCount).fill(0);
    links.forEach(function (link) { counts[link.source]++; counts[link.target]++; });
    links.forEach(function (link) {
        link.kind = kind;
        link.rest = weightBetween(graph, link.source, link.target) * unitsPerWeight;
        link.springStrength = 1 / Math.min(counts[link.source], counts[link.target]);
    });
    return links;
}

// The springs of `graph`: a spring from each city to its nearest, and, up to everyEdgeMaxVertexCount cities,
// one along every edge, the drawing showing these as its connections.
function springLinks(graph, unitsPerWeight) {
    var settings = viewerSettings.springs;
    var everyEdge = graph.vertexCount <= settings.everyEdgeMaxVertexCount ? everyEdgeLinks(graph) : [];
    return asSprings(everyEdge, "every-edge", graph, unitsPerWeight)
        .concat(asSprings(nearestLinks(graph, settings.nearestCount), "nearest", graph, unitsPerWeight));
}

// A force pulling each node towards its placed position, `placed`, by its strength times alpha; 0, off, at first.
function placementPull() {
    var nodes = [];
    var strength = 0;
    var force = function (alpha) {
        nodes.forEach(function (node) {
            node.vx += (node.placed.x - node.x) * strength * alpha;
            node.vy += (node.placed.y - node.y) * strength * alpha;
            node.vz += (node.placed.z - node.z) * strength * alpha;
        });
    };
    force.initialize = function (simulationNodes) { nodes = simulationNodes; };
    force.strength = function (value) { strength = value; return force; };
    return force;
}

// Sets the engine of `drawing` up for its springs: its link force on their rest lengths and strengths, its charge
// and centre forces off, the pull towards the placement added; frozen at the placement until a city is pressed.
// The link force is renamed "springs" and given the springs alone: the 3D build feeds the force named "link" every
// link it draws, tours included, and the springs need not be drawn, nor the tours pull.
// While a city is held the simulation runs hot, nothing holding the others back; let go, the city is free again
// (the 3D build's own drag), and the layout is pulled back towards its placement until the simulation cools.
function configureSprings(drawing) {
    var settings = viewerSettings.springs;
    var forceGraph = drawing.forceGraph;
    drawing.pull = placementPull();
    drawing.held = false;
    forceGraph.d3Force("charge", null).d3Force("center", null).d3Force("placement", drawing.pull)
        .cooldownTime(Infinity).d3AlphaDecay(settings.alphaDecay).d3AlphaMin(frozenAlphaMin);
    // Ends given as the nodes themselves: the force reads them at once, before the engine has any node to look up.
    drawing.springs.forEach(function (link) {
        link.source = drawing.nodes[link.source];
        link.target = drawing.nodes[link.target];
    });
    var springs = forceGraph.d3Force("link").links(drawing.springs).distance(function (link) { return link.rest; })
        .strength(function (link) { return link.springStrength; }).iterations(settings.nearestIterations);
    forceGraph.d3Force("link", null).d3Force("springs", springs);
    // The first move of a held city wakes the engine at its hottest, alpha 1, kept there while the city is held
    // (no decay); a press elsewhere leaves the engine as it is. Let go, it cools at d3's own pace.
    forceGraph.onNodeDrag(function () {
        if (!drawing.held) {
            drawing.held = true;
            drawing.pull.strength(0);
            forceGraph.d3AlphaMin(settings.stopBelowAlpha).d3AlphaDecay(0).d3ReheatSimulation();
        }
    }).onNodeDragEnd(function () {
        drawing.held = false;
        drawing.pull.strength(settings.releasedPull);
        forceGraph.d3AlphaDecay(settings.alphaDecay);
    });
}

// The 3D build ends a drag by sending the page a made-up touch "pointerup", for its camera controls; with the orbit
// controls that pointer was never pressed, and they throw reading where it was. The real pointerup, which follows,
// is enough for them: the made-up one stops here, before them.
window.addEventListener("pointerup", function (event) {
    if (!event.isTrusted && event.pointerType === "touch") {
        event.stopImmediatePropagation();
    }
}, true);

// Puts every city of `drawing` back at its placement, still, and freezes the engine there.
function resetToPlacement(drawing) {
    drawing.nodes.forEach(function (node) {
        node.x = node.placed.x;
        node.y = node.placed.y;
        node.z = node.placed.z;
        node.vx = node.vy = node.vz = 0;
        delete node.fx;
        delete node.fy;
        delete node.fz;
    });
    drawing.pull.strength(0);
    drawing.forceGraph.d3AlphaDecay(viewerSettings.springs.alphaDecay).d3AlphaMin(frozenAlphaMin).d3ReheatSimulation();
}
