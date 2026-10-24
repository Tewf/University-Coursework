// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Draws an instance into an SVG element, whatever its storage: its connections, every tour in its colour, the cities and their numbers.
// Needs viewer-settings.js, graph-weights.js, city-placement.js and drawing-navigation.js loaded first.

// The placement of `graph` fitted into the drawing, {positions, pixelsPerWeight}: the cities placed from its
// weights (city-placement.js), scaled uniformly into the drawing minus its margin, keeping the layout's proportions.
//   positions: where each city is drawn at rest, {x, y} in SVG pixels
//   pixelsPerWeight: that one scale, the drawn length of a unit of weight, since the placement is in weight units
function placementInDrawing(graph) {
    var points = placeCities(graph).map(function (pair) { return { across: pair[0], up: pair[1] }; });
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
    var positions = points.map(function (point) {
        return { x: left + (point.across - acrossMinimum) * scale, y: top + (upMaximum - point.up) * scale };
    });
    return { positions: positions, pixelsPerWeight: scale };
}

// What drawInstance drew last into each SVG element, kept so its cities move in place, every tick:
//   edges: {line, label, first, second}, label null where the weights are not shown
//   tours: {polygon, ring, order}
//   cities: {circle, number}, number null beyond numbersMaxVertexCount cities
var drawnInstances = new WeakMap();

// Sets each of `attributes` on the SVG `element`.
function setSvgAttributes(element, attributes) {
    Object.keys(attributes).forEach(function (name) {
        element.setAttribute(name, attributes[name]);
    });
}

// A new SVG element of `tagName` with `attributes`, in the namespace of `svgElement`.
function makeSvgElement(svgElement, tagName, attributes) {
    var element = document.createElementNS(svgElement.namespaceURI, tagName);
    setSvgAttributes(element, attributes);
    return element;
}

// A new SVG <text> of class `className` holding `content`, `size` high; moveDrawnCities places it.
function makeSvgText(svgElement, className, size, content) {
    var text = makeSvgElement(svgElement, "text", { "class": className, "font-size": size });
    text.textContent = String(content);
    return text;
}

// Draws into `parent` the connections of `graph` faint, an edge for every two cities joined, none where the weight
// is null, each kept in `drawn`. Returns their weights, to draw later over the tours, while the graph has
// at most viewerSettings.weightLabelsMaxVertexCount cities; null beyond.
function drawConnections(parent, graph, drawn) {
    var labels = graph.vertexCount <= viewerSettings.weightLabelsMaxVertexCount ? makeSvgElement(parent, "g", {}) : null;
    for (var first = 1; first < graph.vertexCount; first++) {
        for (var second = 0; second < first; second++) {
            var weight = weightBetween(graph, first, second);
            if (weight === null) {
                continue;
            }
            var edge = { line: makeSvgElement(parent, "line", { "class": "graph-edge" }), label: null, first: first, second: second };
            parent.appendChild(edge.line);
            if (labels !== null) {
                edge.label = makeSvgText(parent, "weight-label", viewerSettings.weightLabelSize, weight);
                labels.appendChild(edge.label);
            }
            drawn.edges.push(edge);
        }
    }
    return labels;
}

// Moves what drawInstance drew last into `svgElement` to `positions`: each city, and with it its edges, their
// weights, the tours and the numbers. Only coordinates change, no element is made, so a tick stays cheap.
function moveDrawnCities(svgElement, positions) {
    var drawn = drawnInstances.get(svgElement);
    drawn.edges.forEach(function (edge) {
        var a = positions[edge.first];
        var b = positions[edge.second];
        setSvgAttributes(edge.line, { x1: a.x, y1: a.y, x2: b.x, y2: b.y });
        if (edge.label !== null) {
            setSvgAttributes(edge.label, { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
        }
    });
    drawn.tours.forEach(function (tour) {
        var corners = tour.order.map(function (city) { return positions[city].x + "," + positions[city].y; });
        var start = positions[tour.order[0]];
        tour.polygon.setAttribute("points", corners.join(" "));
        setSvgAttributes(tour.ring, { cx: start.x, cy: start.y });
    });
    var offset = viewerSettings.vertexNumberOffset;
    drawn.cities.forEach(function (city, index) {
        setSvgAttributes(city.circle, { cx: positions[index].x, cy: positions[index].y });
        if (city.number !== null) {
            setSvgAttributes(city.number, { x: positions[index].x + offset, y: positions[index].y - offset });
        }
    });
}

// Draws `graph` into `svgElement`, replacing what was there, bottom to top, the same for every graph:
//   its connections, while it has at most viewerSettings.connectionsMaxVertexCount cities
//   each tour of `tours`, {order, colour}, a closed path a little transparent, a ring around its start city
//   the connections' weights, readable over the tours, up to weightLabelsMaxVertexCount cities
//   the cities, with their numbers from 1 up to numbersMaxVertexCount cities, beyond that under the pointer
// Each city at `positions`, {x, y}, where force-layout.js has it now; all of it in one group, panned and zoomed
// as drawing-navigation.js says.
function drawInstance(svgElement, graph, tours, positions) {
    svgElement.replaceChildren();
    svgElement.setAttribute("viewBox", "0 0 " + viewerSettings.drawingWidth + " " + viewerSettings.drawingHeight);
    var content = makeSvgElement(svgElement, "g", { transform: viewTransform(graph) });
    svgElement.appendChild(content);
    var drawn = { edges: [], tours: [], cities: [] };
    var weightLabels = graph.vertexCount <= viewerSettings.connectionsMaxVertexCount
        ? drawConnections(content, graph, drawn) : null;
    tours.forEach(function (tour) {
        var drawnTour = {
            polygon: makeSvgElement(content, "polygon", {
                "class": "tour-edge", stroke: tour.colour,
                "stroke-width": viewerSettings.tourEdgeWidth, "stroke-opacity": viewerSettings.tourOpacity
            }),
            ring: makeSvgElement(content, "circle", {
                "class": "tour-start", r: viewerSettings.tourStartRingRadius,
                stroke: tour.colour, "stroke-width": viewerSettings.tourEdgeWidth
            }),
            order: tour.order
        };
        content.appendChild(drawnTour.polygon);
        content.appendChild(drawnTour.ring);
        drawn.tours.push(drawnTour);
    });
    if (weightLabels !== null) {
        content.appendChild(weightLabels);
    }
    for (var city = 0; city < graph.vertexCount; city++) {
        // data-city: what a press on the city grabs, to drag it.
        var drawnCity = { circle: makeSvgElement(content, "circle", { "class": "city", r: viewerSettings.cityRadius, "data-city": city }), number: null };
        // Hovering a city shows its number, from 1 as in the files.
        var title = makeSvgElement(content, "title", {});
        title.textContent = "city " + (city + 1);
        drawnCity.circle.appendChild(title);
        content.appendChild(drawnCity.circle);
        if (graph.vertexCount <= viewerSettings.numbersMaxVertexCount) {
            drawnCity.number = makeSvgText(content, "vertex-number", viewerSettings.vertexNumberSize, city + 1);
            content.appendChild(drawnCity.number);
        }
        drawn.cities.push(drawnCity);
    }
    drawnInstances.set(svgElement, drawn);
    moveDrawnCities(svgElement, positions);
}
