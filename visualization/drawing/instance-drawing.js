// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Draws an instance into an SVG element, whatever its storage: its connections, every tour in its colour, the cities and their numbers.
// Needs viewer-settings.js, graph-weights.js, city-placement.js and drawing-navigation.js loaded first.

// A GEO coordinate, DDD.MM (degrees, then minutes after the point), in decimal degrees.
function degreesFromDegreesAndMinutes(degreesAndMinutes) {
    var degrees = Math.trunc(degreesAndMinutes);
    return degrees + (degreesAndMinutes - degrees) * 100 / 60;
}

// The positions to draw the cities of `graph` at, in SVG pixels.
//   no coordinates in the file: the cities placed from the weights (city-placement.js)
//   geographic: across is the longitude, the second number, up is the latitude, so north is up
//   otherwise across is x, up is y, as on a plotted plane
//   scaled uniformly into the drawing minus its margin, keeping the instance's proportions
function drawingPositions(graph) {
    var pairs = graph.coordinates !== null ? graph.coordinates : placeCities(graph);
    var points = pairs.map(function (pair) {
        if (graph.coordinates !== null && graph.geographic) {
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

// A new SVG <text> of class `className` holding `content`, at (x, y), `size` high.
function makeSvgText(svgElement, className, x, y, size, content) {
    var text = makeSvgElement(svgElement, "text", { "class": className, x: x, y: y, "font-size": size });
    text.textContent = String(content);
    return text;
}

// Draws into `parent` the connections of `graph` faint: an edge for every two cities joined, none where the weight is null.
// Returns their weights, each at its edge's middle, to draw later over the tours, while the graph has
// at most viewerSettings.weightLabelsMaxVertexCount cities; null beyond.
function drawConnections(parent, graph, positions) {
    var labels = graph.vertexCount <= viewerSettings.weightLabelsMaxVertexCount ? makeSvgElement(parent, "g", {}) : null;
    for (var first = 1; first < graph.vertexCount; first++) {
        for (var second = 0; second < first; second++) {
            var weight = weightBetween(graph, first, second);
            if (weight === null) {
                continue;
            }
            var a = positions[first];
            var b = positions[second];
            parent.appendChild(makeSvgElement(parent, "line", {
                "class": "graph-edge", x1: a.x, y1: a.y, x2: b.x, y2: b.y
            }));
            if (labels !== null) {
                labels.appendChild(makeSvgText(parent, "weight-label", (a.x + b.x) / 2, (a.y + b.y) / 2,
                    viewerSettings.weightLabelSize, weight));
            }
        }
    }
    return labels;
}

// Draws `graph` into `svgElement`, replacing what was there, bottom to top, the same for every graph:
//   its connections, while it has at most viewerSettings.connectionsMaxVertexCount cities
//   each tour of `tours`, {order, colour}, a closed path a little transparent, a ring around its start city
//   the connections' weights, readable over the tours, up to weightLabelsMaxVertexCount cities
//   the cities, with their numbers from 1 up to numbersMaxVertexCount cities, beyond that under the pointer
// All of it in one group, panned and zoomed as drawing-navigation.js says, each city where it was left by hand.
function drawInstance(svgElement, graph, tours) {
    svgElement.replaceChildren();
    svgElement.setAttribute("viewBox", "0 0 " + viewerSettings.drawingWidth + " " + viewerSettings.drawingHeight);
    var content = makeSvgElement(svgElement, "g", { transform: viewTransform(graph) });
    svgElement.appendChild(content);
    var positions = navigatedPositions(graph, drawingPositions(graph));
    var weightLabels = graph.vertexCount <= viewerSettings.connectionsMaxVertexCount
        ? drawConnections(content, graph, positions) : null;
    tours.forEach(function (tour) {
        var corners = tour.order.map(function (city) { return positions[city].x + "," + positions[city].y; });
        var start = positions[tour.order[0]];
        content.appendChild(makeSvgElement(content, "polygon", {
            "class": "tour-edge", points: corners.join(" "), stroke: tour.colour,
            "stroke-width": viewerSettings.tourEdgeWidth, "stroke-opacity": viewerSettings.tourOpacity
        }));
        content.appendChild(makeSvgElement(content, "circle", {
            "class": "tour-start", cx: start.x, cy: start.y, r: viewerSettings.tourStartRingRadius,
            stroke: tour.colour, "stroke-width": viewerSettings.tourEdgeWidth
        }));
    });
    if (weightLabels !== null) {
        content.appendChild(weightLabels);
    }
    positions.forEach(function (position, city) {
        // data-city: what a press on the city grabs, to drag it.
        var circle = makeSvgElement(content, "circle", {
            "class": "city", cx: position.x, cy: position.y, r: viewerSettings.cityRadius, "data-city": city
        });
        // Hovering a city shows its number, from 1 as in the files.
        var title = makeSvgElement(content, "title", {});
        title.textContent = "city " + (city + 1);
        circle.appendChild(title);
        content.appendChild(circle);
        if (graph.vertexCount <= viewerSettings.numbersMaxVertexCount) {
            var offset = viewerSettings.vertexNumberOffset;
            content.appendChild(makeSvgText(content, "vertex-number", position.x + offset, position.y - offset,
                viewerSettings.vertexNumberSize, city + 1));
        }
    });
}
