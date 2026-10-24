// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Draws an instance's cities into an SVG element, and a tour over them when one is given.
// Needs viewer-settings.js and tsplib-distances.js loaded first.

// The positions to draw the cities at, in SVG pixels, or null when the file gives none.
//   NODE_COORD_SECTION first, else DISPLAY_DATA_SECTION, else null
//   GEO lists latitude first: across is the longitude, the second number, so a map is not mirrored
//   scaled uniformly into the drawing minus its margin; up is north, or larger y, as on a map
function drawingPositions(instance) {
    var source = instance.coordinates !== null ? instance.coordinates : instance.displayCoordinates;
    if (source === null) {
        return null;
    }
    var isGeographical = instance.coordinates !== null && instance.weightType === "GEO";
    var points = source.map(function (city) {
        if (isGeographical) {
            return { across: geographicalToRadians(city.y), up: geographicalToRadians(city.x) };
        }
        return { across: city.x, up: city.y };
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

// Draws `instance` into `svgElement`, replacing what was there: the closed tour
// `order` first when it is not null, then the cities over it, the start city larger.
//   returns false and leaves the drawing empty when the instance has no positions to draw
function drawInstance(svgElement, instance, order) {
    svgElement.replaceChildren();
    svgElement.setAttribute("viewBox", "0 0 " + viewerSettings.drawingWidth + " " + viewerSettings.drawingHeight);
    var positions = drawingPositions(instance);
    if (positions === null) {
        return false;
    }
    if (order !== null) {
        var corners = order.map(function (city) { return positions[city].x + "," + positions[city].y; });
        svgElement.appendChild(makeSvgElement(svgElement, "polygon", {
            "class": "tour-edge", points: corners.join(" "), "stroke-width": viewerSettings.tourEdgeWidth
        }));
    }
    var startCity = order !== null ? order[0] : -1;
    positions.forEach(function (position, city) {
        var isStart = city === startCity;
        var circle = makeSvgElement(svgElement, "circle", {
            "class": isStart ? "city start-city" : "city", cx: position.x, cy: position.y,
            r: isStart ? viewerSettings.startCityRadius : viewerSettings.cityRadius
        });
        // Hovering a city shows its number, from 1 as in the files.
        var title = makeSvgElement(svgElement, "title", {});
        title.textContent = "city " + (city + 1);
        circle.appendChild(title);
        svgElement.appendChild(circle);
    });
    return true;
}
