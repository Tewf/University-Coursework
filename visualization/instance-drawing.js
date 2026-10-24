// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Draws an instance into an SVG element: the whole graph with its weights when it is small, every tour in its colour, the cities.
// Needs viewer-settings.js and graph-weights.js loaded first.

// A GEO coordinate, DDD.MM (degrees, then minutes after the point), in decimal degrees.
function degreesFromDegreesAndMinutes(degreesAndMinutes) {
    var degrees = Math.trunc(degreesAndMinutes);
    return degrees + (degreesAndMinutes - degrees) * 100 / 60;
}

// The positions to draw the cities of `graph` at, in SVG pixels, or null when it has no coordinates.
//   geographic: across is the longitude, the second number, up is the latitude, so north is up
//   otherwise across is x, up is y, as on a plotted plane
//   scaled uniformly into the drawing minus its margin, keeping the instance's proportions
function drawingPositions(graph) {
    if (graph.coordinates === null) {
        return null;
    }
    var points = graph.coordinates.map(function (pair) {
        if (graph.geographic) {
            return { across: degreesFromDegreesAndMinutes(pair[1]), up: degreesFromDegreesAndMinutes(pair[0]) };
        }
        return { across: pair[0], up: pair[1] };
    });
    var acrossValues = points.map(function (point) { return point.across; });
    var upValues = points.map(function (point) { return point.up; });
    var acrossMinimum = Math.min.apply(null, acrossValues);
    var upMaximum = Math.max.apply(null, upValues);
    // One city, or all on a line: a span of 0 would divide by zero.
    var acrossSpan = Math.max.apply(null, acrossValues) - acrossMinimum || 1;
    var upSpan = upMaximum - Math.min.apply(null, upValues) || 1;

    var margin = viewerSettings.drawingMargin;
    var usableWidth = viewerSettings.drawingWidth - 2 * margin;
    var usableHeight = viewerSettings.drawingHeight - 2 * margin;
    var scale = Math.min(usableWidth / acrossSpan, usableHeight / upSpan);
    var left = margin + (usableWidth - acrossSpan * scale) / 2;
    var top = margin + (usableHeight - upSpan * scale) / 2;
    return points.map(function (point) {
        return { x: left + (point.across - acrossMinimum) * scale, y: top + (upMaximum - point.up) * scale };
    });
}

// A new SVG element of `tagName` with `attributes`, in the namespace of `svgElement`.
function makeSvgElement(svgElement, tagName, attributes) {
    var element = document.createElementNS(svgElement.namespaceURI, tagName);
    Object.keys(attributes).forEach(function (name) {
        element.setAttribute(name, attributes[name]);
    });
    return element;
}

// True when `graph` is drawn whole: every edge with its weight, every city with its number.
// Beyond viewerSettings.wholeGraphMaxVertexCount cities the weights go to the matrix instead.
function showsWholeGraph(graph) {
    return graph.coordinates !== null && graph.vertexCount <= viewerSettings.wholeGraphMaxVertexCount;
}

// A new SVG <text> of class `className` holding `content`, at (x, y), `size` high.
function makeSvgText(svgElement, className, x, y, size, content) {
    var text = makeSvgElement(svgElement, "text", { "class": className, x: x, y: y, "font-size": size });
    text.textContent = String(content);
    return text;
}

// Draws every edge of `graph` faint, returning its weights, each at its edge's middle, to draw later on top.
function drawWholeGraph(svgElement, graph, positions) {
    var labels = makeSvgElement(svgElement, "g", {});
    for (var first = 1; first < graph.vertexCount; first++) {
        for (var second = 0; second < first; second++) {
            var a = positions[first];
            var b = positions[second];
            svgElement.appendChild(makeSvgElement(svgElement, "line", {
                "class": "graph-edge", x1: a.x, y1: a.y, x2: b.x, y2: b.y
            }));
            labels.appendChild(makeSvgText(svgElement, "weight-label", (a.x + b.x) / 2, (a.y + b.y) / 2,
                viewerSettings.weightLabelSize, weightBetween(graph, first, second)));
        }
    }
    return labels;
}

// Draws `graph` into `svgElement`, replacing what was there, bottom to top: the whole graph's edges
// when it is small; each tour of `tours`, {order, colour}, as a closed path a little transparent with a
// ring around its start city; the weights, readable over the tours; the cities, and their numbers when small.
//   returns false and leaves the drawing empty when the graph has no coordinates
function drawInstance(svgElement, graph, tours) {
    svgElement.replaceChildren();
    svgElement.setAttribute("viewBox", "0 0 " + viewerSettings.drawingWidth + " " + viewerSettings.drawingHeight);
    var positions = drawingPositions(graph);
    if (positions === null) {
        return false;
    }
    var weightLabels = showsWholeGraph(graph) ? drawWholeGraph(svgElement, graph, positions) : null;
    tours.forEach(function (tour) {
        var corners = tour.order.map(function (city) { return positions[city].x + "," + positions[city].y; });
        var start = positions[tour.order[0]];
        svgElement.appendChild(makeSvgElement(svgElement, "polygon", {
            "class": "tour-edge", points: corners.join(" "), stroke: tour.colour,
            "stroke-width": viewerSettings.tourEdgeWidth, "stroke-opacity": viewerSettings.tourOpacity
        }));
        svgElement.appendChild(makeSvgElement(svgElement, "circle", {
            "class": "tour-start", cx: start.x, cy: start.y, r: viewerSettings.tourStartRingRadius,
            stroke: tour.colour, "stroke-width": viewerSettings.tourEdgeWidth
        }));
    });
    if (weightLabels !== null) {
        svgElement.appendChild(weightLabels);
    }
    positions.forEach(function (position, city) {
        var circle = makeSvgElement(svgElement, "circle", {
            "class": "city", cx: position.x, cy: position.y, r: viewerSettings.cityRadius
        });
        // Hovering a city shows its number, from 1 as in the files.
        var title = makeSvgElement(svgElement, "title", {});
        title.textContent = "city " + (city + 1);
        circle.appendChild(title);
        svgElement.appendChild(circle);
        if (showsWholeGraph(graph)) {
            var offset = viewerSettings.vertexNumberOffset;
            svgElement.appendChild(makeSvgText(svgElement, "vertex-number", position.x + offset, position.y - offset,
                viewerSettings.vertexNumberSize, city + 1));
        }
    });
    return true;
}
