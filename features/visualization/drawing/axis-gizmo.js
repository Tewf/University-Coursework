// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The axis gizmo in a corner of a 3D drawing, as in Blender's viewport: Blender's X, Y and Z turning with the camera,
// each end a circle that, clicked, looks from that side. Redrawn every frame.
// Needs viewer-settings.js and blender-navigation.js loaded first; works on a drawing made by instance-drawing.js.

var svgNamespace = "http://www.w3.org/2000/svg";

// Blender's axes in the scene's: its X is the scene's x, its Y the scene's -z, its Z the scene's y; and the side of
// blenderViews each end looks from.
var gizmoAxes = [
    { name: "X", colour: "x", direction: { x: 1, y: 0, z: 0 }, positiveSide: "right", negativeSide: "left" },
    { name: "Y", colour: "y", direction: { x: 0, y: 0, z: -1 }, positiveSide: "back", negativeSide: "front" },
    { name: "Z", colour: "z", direction: { x: 0, y: 1, z: 0 }, positiveSide: "top", negativeSide: "bottom" }
];

// A new SVG element of `tagName` with `attributes`, appended to `parent`.
function makeGizmoElement(parent, tagName, attributes) {
    var element = document.createElementNS(svgNamespace, tagName);
    Object.keys(attributes).forEach(function (name) { element.setAttribute(name, attributes[name]); });
    parent.appendChild(element);
    return element;
}

// Builds the gizmo of `drawing` into its .drawing-gizmo: for each axis a line and two circles, the positive
// one filled and lettered, the negative one a ring; a click on either looks from that side.
function buildAxisGizmo(drawing) {
    var settings = viewerSettings.gizmo;
    var size = 2 * (settings.axisLength + settings.endRadius + 2);
    var svg = makeGizmoElement(drawing.element.querySelector(".drawing-gizmo"), "svg", {
        width: size, height: size, viewBox: [-size / 2, -size / 2, size, size].join(" "), "aria-hidden": "true"
    });
    drawing.gizmo = [];
    gizmoAxes.forEach(function (axis) {
        var colour = settings.colours[axis.colour];
        var line = makeGizmoElement(svg, "line", { x1: 0, y1: 0, stroke: colour, "stroke-width": 2 });
        [1, -1].forEach(function (sign) {
            var end = makeGizmoElement(svg, "g", { "class": "gizmo-end" });
            var title = makeGizmoElement(end, "title", {});
            title.textContent = "look from " + (sign > 0 ? axis.positiveSide : axis.negativeSide) + " (" + (sign > 0 ? "" : "-") + axis.name + ")";
            makeGizmoElement(end, "circle", sign > 0 ? { r: settings.endRadius, fill: colour }
                : { r: settings.endRadius - 1, fill: viewerSettings.colours.background, stroke: colour, "stroke-width": 2 });
            if (sign > 0) {
                makeGizmoElement(end, "text", { "class": "gizmo-letter", "text-anchor": "middle", "dominant-baseline": "central" }).textContent = axis.name;
            }
            end.addEventListener("click", function () {
                lookFrom(drawing, sign > 0 ? axis.positiveSide : axis.negativeSide, viewerSettings.navigation.viewTransition);
            });
            drawing.gizmo.push({ axis: axis, sign: sign, end: end, line: sign > 0 ? line : null });
        });
    });
}

// Turns the gizmo of `drawing` with its camera: each end where its axis points on the screen, the nearer ends drawn last.
function drawAxisGizmo(drawing) {
    var view = drawing.forceGraph.camera().matrixWorldInverse.elements;
    var length = viewerSettings.gizmo.axisLength;
    drawing.gizmo.forEach(function (item) {
        var d = item.axis.direction;
        item.right = item.sign * (view[0] * d.x + view[4] * d.y + view[8] * d.z) * length;
        item.down = -item.sign * (view[1] * d.x + view[5] * d.y + view[9] * d.z) * length;
        item.depth = item.sign * (view[2] * d.x + view[6] * d.y + view[10] * d.z);
        item.end.setAttribute("transform", "translate(" + item.right + " " + item.down + ")");
        if (item.line !== null) {
            item.line.setAttribute("x2", item.right);
            item.line.setAttribute("y2", item.down);
        }
    });
    drawing.gizmo.slice().sort(function (a, b) { return a.depth - b.depth; }).forEach(function (item) {
        item.end.parentNode.appendChild(item.end);
    });
}
