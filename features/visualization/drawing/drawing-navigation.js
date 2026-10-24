// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Panning and zooming a drawing, kept for the page's life: display only, the weights never change.
// Needs viewer-settings.js loaded first.

// Per graph: its drawing's view, a pan {x, y} then a zoom `scale`, in the drawing's units.
// Kept by graph, so a panel closed and opened again finds its view as it was left.
var drawingViews = new WeakMap();

// The view of `graph`, created at rest the first time it is asked for.
function viewOf(graph) {
    if (!drawingViews.has(graph)) {
        drawingViews.set(graph, { x: 0, y: 0, scale: 1 });
    }
    return drawingViews.get(graph);
}

// The SVG transform of the drawing's content: the pan, then the zoom.
function viewTransform(graph) {
    var view = viewOf(graph);
    return "translate(" + view.x + " " + view.y + ") scale(" + view.scale + ")";
}

// Puts the view of `graph` back at rest: no pan, no zoom.
function resetView(graph) {
    drawingViews.delete(graph);
}

// The point under the pointer of `event`: {inViewBox}, in the drawing's units, and {x, y}, the same point
// before the pan and the zoom, which is where a city dragged there belongs.
function pointerInDrawing(svgElement, graph, event) {
    var point = svgElement.createSVGPoint();
    point.x = event.clientX;
    point.y = event.clientY;
    var inViewBox = point.matrixTransform(svgElement.getScreenCTM().inverse());
    var view = viewOf(graph);
    return { inViewBox: inViewBox, x: (inViewBox.x - view.x) / view.scale, y: (inViewBox.y - view.y) / view.scale };
}

// Changes the zoom of `graph` by `factor`, around the point `around` of the view box, so it stays under the pointer.
function zoomAround(graph, around, factor) {
    var view = viewOf(graph);
    var scale = Math.min(viewerSettings.largestZoom, Math.max(viewerSettings.smallestZoom, view.scale * factor));
    var applied = scale / view.scale;
    view.x = around.x - (around.x - view.x) * applied;
    view.y = around.y - (around.y - view.y) * applied;
    view.scale = scale;
}

// Wires `svgElement`, which draws `graph`: the background pressed pans, the wheel zooms around the pointer;
// a press on a city is left to force-layout.js. `redraw()` draws again, once per animation frame at most.
function wireDrawingNavigation(svgElement, graph, redraw) {
    var pan = null;
    var redrawPending = false;
    var redrawSoon = function () {
        if (!redrawPending) {
            redrawPending = true;
            window.requestAnimationFrame(function () { redrawPending = false; redraw(); });
        }
    };
    svgElement.addEventListener("pointerdown", function (event) {
        if (event.target.closest("[data-city]") !== null) {
            return;
        }
        var view = viewOf(graph);
        pan = { from: pointerInDrawing(svgElement, graph, event).inViewBox, viewFrom: { x: view.x, y: view.y } };
        svgElement.setPointerCapture(event.pointerId);
        event.preventDefault();
    });
    svgElement.addEventListener("pointermove", function (event) {
        if (pan === null) {
            return;
        }
        var view = viewOf(graph);
        var point = pointerInDrawing(svgElement, graph, event).inViewBox;
        view.x = pan.viewFrom.x + point.x - pan.from.x;
        view.y = pan.viewFrom.y + point.y - pan.from.y;
        redrawSoon();
    });
    ["pointerup", "pointercancel"].forEach(function (name) {
        svgElement.addEventListener(name, function () { pan = null; });
    });
    svgElement.addEventListener("wheel", function (event) {
        event.preventDefault();
        zoomAround(graph, pointerInDrawing(svgElement, graph, event).inViewBox, Math.exp(-event.deltaY * viewerSettings.zoomPerWheelStep));
        redrawSoon();
    }, { passive: false });
}
