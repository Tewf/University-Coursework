// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Moving cities by hand, panning and zooming a drawing, kept for the page's life: display only, the weights never change.
// Needs viewer-settings.js loaded first.

// Per graph: the cities moved by hand, {city: {x, y}} in drawing units, and the view, a pan then a zoom.
// Kept by graph, so a panel closed and opened again finds its cities where they were left.
var drawingNavigation = new WeakMap();

// The navigation of `graph`, created at rest the first time it is asked for.
function navigationOf(graph) {
    if (!drawingNavigation.has(graph)) {
        drawingNavigation.set(graph, { moved: {}, view: { x: 0, y: 0, scale: 1 } });
    }
    return drawingNavigation.get(graph);
}

// `positions`, where the drawing places the cities, with each city moved by hand where it was left.
function navigatedPositions(graph, positions) {
    var moved = navigationOf(graph).moved;
    return positions.map(function (position, city) { return moved[city] || position; });
}

// The SVG transform of the drawing's content: the pan, then the zoom.
function viewTransform(graph) {
    var view = navigationOf(graph).view;
    return "translate(" + view.x + " " + view.y + ") scale(" + view.scale + ")";
}

// Puts every city of `graph` back where the drawing places it, and the view at rest.
function resetLayout(graph) {
    drawingNavigation.delete(graph);
}

// The point under the pointer of `event`: {inViewBox}, in the drawing's units, and {x, y}, the same point
// before the pan and the zoom, which is where a city dragged there belongs.
function pointerInDrawing(svgElement, graph, event) {
    var point = svgElement.createSVGPoint();
    point.x = event.clientX;
    point.y = event.clientY;
    var inViewBox = point.matrixTransform(svgElement.getScreenCTM().inverse());
    var view = navigationOf(graph).view;
    return { inViewBox: inViewBox, x: (inViewBox.x - view.x) / view.scale, y: (inViewBox.y - view.y) / view.scale };
}

// Changes the zoom of `graph` by `factor`, around the point `around` of the view box, so it stays under the pointer.
function zoomAround(graph, around, factor) {
    var view = navigationOf(graph).view;
    var scale = Math.min(viewerSettings.largestZoom, Math.max(viewerSettings.smallestZoom, view.scale * factor));
    var applied = scale / view.scale;
    view.x = around.x - (around.x - view.x) * applied;
    view.y = around.y - (around.y - view.y) * applied;
    view.scale = scale;
}

// Wires `svgElement`, which draws `graph`: a city pressed is dragged where the pointer goes, the background
// pressed pans, the wheel zooms around the pointer. `redraw()` draws again, once per animation frame at most.
function wireDrawingNavigation(svgElement, graph, redraw) {
    var drag = null;
    var redrawPending = false;
    var redrawSoon = function () {
        if (!redrawPending) {
            redrawPending = true;
            window.requestAnimationFrame(function () { redrawPending = false; redraw(); });
        }
    };
    svgElement.addEventListener("pointerdown", function (event) {
        var city = event.target.closest("[data-city]");
        var view = navigationOf(graph).view;
        drag = city !== null ? { city: Number(city.dataset.city) }
            : { from: pointerInDrawing(svgElement, graph, event).inViewBox, viewFrom: { x: view.x, y: view.y } };
        svgElement.setPointerCapture(event.pointerId);
        event.preventDefault();
    });
    svgElement.addEventListener("pointermove", function (event) {
        if (drag === null) {
            return;
        }
        var navigation = navigationOf(graph);
        var point = pointerInDrawing(svgElement, graph, event);
        if (drag.city !== undefined) {
            navigation.moved[drag.city] = { x: point.x, y: point.y };
        } else {
            navigation.view.x = drag.viewFrom.x + point.inViewBox.x - drag.from.x;
            navigation.view.y = drag.viewFrom.y + point.inViewBox.y - drag.from.y;
        }
        redrawSoon();
    });
    ["pointerup", "pointercancel"].forEach(function (name) {
        svgElement.addEventListener(name, function () { drag = null; });
    });
    svgElement.addEventListener("wheel", function (event) {
        event.preventDefault();
        zoomAround(graph, pointerInDrawing(svgElement, graph, event).inViewBox, Math.exp(-event.deltaY * viewerSettings.zoomPerWheelStep));
        redrawSoon();
    }, { passive: false });
}
