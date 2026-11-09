// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Moves the camera of a 3D drawing as Blender's viewport does: the mouse orbits, pans and zooms, the numpad gives
// the views, Home frames every city and numpad "." the selected one. The drawing's "?" says it all.
// Needs viewer-settings.js loaded first; works on a drawing made by instance-drawing.js.

// Blender's views, its Z up, as the side the camera looks from, in the scene's axes, whose y is up: Blender's
// X is the scene's x, its Y the scene's -z, its Z the scene's y. Looking straight down or up, the camera is
// nudged towards +z, so that Blender's Y shows up the screen from the top and down it from below.
var blenderViews = {
    front: { x: 0, y: 0, z: 1 },
    back: { x: 0, y: 0, z: -1 },
    right: { x: 1, y: 0, z: 0 },
    left: { x: -1, y: 0, z: 0 },
    top: { x: 0, y: 1, z: 1e-6 },
    bottom: { x: 0, y: -1, z: 1e-6 }
};

// The keys of the views, as Blender's numpad, and the same digits above the letters for a keyboard without one
// (Blender's "emulate numpad"): the view, then the view with Ctrl held, the opposite side.
var viewKeys = {
    Numpad1: ["front", "back"], Digit1: ["front", "back"],
    Numpad3: ["right", "left"], Digit3: ["right", "left"],
    Numpad7: ["top", "bottom"], Digit7: ["top", "bottom"]
};

// The camera of `drawing`, the point it turns around, and the vector from that point to the camera.
function cameraOf(drawing) {
    var camera = drawing.forceGraph.camera();
    var target = drawing.forceGraph.controls().target;
    return {
        camera: camera, target: target,
        offset: { x: camera.position.x - target.x, y: camera.position.y - target.y, z: camera.position.z - target.z }
    };
}

// Moves the camera of `drawing` to `position`, looking at `target`, both {x, y, z}; in `milliseconds`, 0 at once.
function moveCamera(drawing, position, target, milliseconds) {
    drawing.forceGraph.cameraPosition(position, target, milliseconds);
}

// Looks at `drawing` from the side `side` of blenderViews, at the same distance from the same point.
function lookFrom(drawing, side, milliseconds) {
    var view = cameraOf(drawing);
    var distance = Math.hypot(view.offset.x, view.offset.y, view.offset.z);
    var direction = blenderViews[side];
    var length = Math.hypot(direction.x, direction.y, direction.z);
    moveCamera(drawing, {
        x: view.target.x + direction.x / length * distance,
        y: view.target.y + direction.y / length * distance,
        z: view.target.z + direction.z / length * distance
    }, { x: view.target.x, y: view.target.y, z: view.target.z }, milliseconds);
}

// Frames every city of `drawing`, looking the way the camera looks now (Blender's Home).
// The library frames the cities' 3D objects by their world matrices, and only its animated frames move the objects to
// their cities and update those matrices: a panel framed before its first frame, as one opened out of view is, would
// find every object at the middle and fill the view with one sphere. So each is put at its city first, its own matrix
// updated, since the scene does not reach them before they are first drawn. The camera's shape is the window's until
// that first frame too, and a camera wider than its drawing is framed too close: it is given the drawing's shape.
function frameAll(drawing, milliseconds) {
    var scene = drawing.element.querySelector(".drawing-scene");
    var camera = drawing.forceGraph.camera();
    if (scene.clientHeight > 0) {
        camera.aspect = scene.clientWidth / scene.clientHeight;
        camera.updateProjectionMatrix();
    }
    drawing.forceGraph.scene().updateMatrixWorld(true);
    drawing.nodes.forEach(function (node) {
        if (node.__threeObj) {
            node.__threeObj.position.set(node.x, node.y, node.z);
            node.__threeObj.updateMatrixWorld(true);
        }
    });
    drawing.forceGraph.zoomToFit(milliseconds, viewerSettings.space.framePadding);
}

// Frames the selected city of `drawing`, looking the way the camera looks now, close enough to see its neighbours
// (Blender's numpad "."): selectedFrameRadius scene units around it fill the view.
function frameSelected(drawing) {
    var city = drawing.selected;
    if (!city) {
        return;
    }
    var view = cameraOf(drawing);
    var length = Math.hypot(view.offset.x, view.offset.y, view.offset.z) || 1;
    var distance = viewerSettings.navigation.selectedFrameRadius / Math.tan(view.camera.fov / 2 * Math.PI / 180);
    moveCamera(drawing, {
        x: city.x + view.offset.x / length * distance,
        y: city.y + view.offset.y / length * distance,
        z: city.z + view.offset.z / length * distance
    }, { x: city.x, y: city.y, z: city.z }, viewerSettings.navigation.viewTransition);
}

// Switches `drawing` between perspective and orthographic (Blender's numpad 5). Orthographic is approached by a
// narrow field of view from far away, the distance scaled so that what is in view stays the same size.
function togglePerspective(drawing) {
    var view = cameraOf(drawing);
    var narrow = viewerSettings.navigation.orthographicFieldOfView;
    if (drawing.perspectiveFieldOfView === undefined) {
        drawing.perspectiveFieldOfView = view.camera.fov;
    }
    var nextFieldOfView = view.camera.fov === narrow ? drawing.perspectiveFieldOfView : narrow;
    var scale = Math.tan(view.camera.fov / 2 * Math.PI / 180) / Math.tan(nextFieldOfView / 2 * Math.PI / 180);
    view.camera.fov = nextFieldOfView;
    view.camera.updateProjectionMatrix();
    view.camera.position.set(view.target.x + view.offset.x * scale, view.target.y + view.offset.y * scale, view.target.z + view.offset.z * scale);
    drawing.orthographic = nextFieldOfView === narrow;
}

// The first view of `drawing`, and the one "reset layout" brings back: perspective, from the front, every city in view.
function lookFromFront(drawing) {
    if (drawing.orthographic) {
        togglePerspective(drawing);
    }
    moveCamera(drawing, { x: 0, y: 0, z: 1 }, { x: 0, y: 0, z: 0 }, 0);
    // Turned to face the middle at once: framing reads which way the camera looks.
    drawing.forceGraph.controls().update();
    frameAll(drawing, 0);
}

// Turns the camera of `drawing` around the point it looks at, as the orbit controls do for a left drag:
// a drag the height of the drawing turns it a full turn; across, around the scene's up, along, towards it.
function orbitBy(drawing, right, down) {
    var view = cameraOf(drawing);
    var height = drawing.element.clientHeight || 1;
    var radius = Math.hypot(view.offset.x, view.offset.y, view.offset.z);
    var around = Math.atan2(view.offset.x, view.offset.z) - 2 * Math.PI * right / height;
    var fromUp = Math.min(Math.PI - 1e-6, Math.max(1e-6, Math.acos(view.offset.y / radius) - 2 * Math.PI * down / height));
    view.camera.position.set(view.target.x + radius * Math.sin(fromUp) * Math.sin(around),
        view.target.y + radius * Math.cos(fromUp), view.target.z + radius * Math.sin(fromUp) * Math.cos(around));
}

// Slides the camera of `drawing` and the point it looks at together, so the scene follows the pointer.
function panBy(drawing, right, down) {
    var view = cameraOf(drawing);
    var perPixel = 2 * Math.hypot(view.offset.x, view.offset.y, view.offset.z) * Math.tan(view.camera.fov / 2 * Math.PI / 180)
        / (drawing.element.clientHeight || 1);
    var axes = view.camera.matrix.elements;
    ["x", "y", "z"].forEach(function (axis, index) {
        var move = -right * perPixel * axes[index] + down * perPixel * axes[4 + index];
        view.camera.position[axis] += move;
        view.target[axis] += move;
    });
}

// Brings the camera of `drawing` nearer the point it looks at for a drag up, farther for a drag down.
function zoomBy(drawing, down) {
    var view = cameraOf(drawing);
    var factor = Math.exp(down * viewerSettings.navigation.zoomPerPixel);
    view.camera.position.set(view.target.x + view.offset.x * factor, view.target.y + view.offset.y * factor, view.target.z + view.offset.z * factor);
}

// What a press of `button` with the keys of `event` does, as in Blender, or null for the 3D build's own handling
// (a left press: a city dragged, else the view turned). Alt with the left button stands for the middle one, for touchpads.
function navigationFor(event) {
    var middle = event.button === 1 || (event.button === 0 && event.altKey);
    if (middle) {
        return event.shiftKey ? panBy : (event.ctrlKey ? function (drawing, right, down) { zoomBy(drawing, down); } : orbitBy);
    }
    return event.button === 2 ? panBy : null;
}

// Selects `city` of `drawing`, a node, or none for null: the one numpad "." frames, drawn in the selection's colour.
function selectCity(drawing, city) {
    drawing.selected = city;
    drawing.forceGraph.nodeColor(drawing.forceGraph.nodeColor());
}

// Wires Blender's navigation into `drawing`: the presses the 3D build would misread are taken before it, in the
// capture phase, and the keys are read while the drawing has the focus, which a press gives it. A click selects a city.
function wireBlenderNavigation(drawing) {
    var element = drawing.element;
    drawing.forceGraph.onNodeClick(function (node) { selectCity(drawing, node); })
        .onBackgroundClick(function () { selectCity(drawing, null); });
    var scene = element.querySelector(".drawing-scene");
    var dragging = null;
    scene.addEventListener("pointerdown", function (event) {
        element.focus({ preventScroll: true });
        var move = navigationFor(event);
        if (move === null) {
            return;
        }
        event.stopImmediatePropagation();
        event.preventDefault();
        scene.setPointerCapture(event.pointerId);
        dragging = { move: move, x: event.clientX, y: event.clientY };
    }, true);
    scene.addEventListener("pointermove", function (event) {
        if (dragging !== null) {
            dragging.move(drawing, event.clientX - dragging.x, event.clientY - dragging.y);
            dragging.x = event.clientX;
            dragging.y = event.clientY;
        }
    });
    ["pointerup", "pointercancel"].forEach(function (name) {
        scene.addEventListener(name, function () { dragging = null; });
    });
    // No menu on the right button, no paste on the middle one: both drive the view.
    scene.addEventListener("contextmenu", function (event) { event.preventDefault(); });
    scene.addEventListener("mousedown", function (event) {
        if (event.button === 1) {
            event.preventDefault();
        }
    });
    element.addEventListener("keydown", function (event) {
        var transition = viewerSettings.navigation.viewTransition;
        if (viewKeys[event.code]) {
            lookFrom(drawing, viewKeys[event.code][event.ctrlKey ? 1 : 0], transition);
        } else if (event.code === "Numpad5" || event.code === "Digit5") {
            togglePerspective(drawing);
        } else if (event.code === "Home") {
            frameAll(drawing, transition);
        } else if (event.code === "NumpadDecimal" || event.code === "Period") {
            frameSelected(drawing);
        } else {
            return;
        }
        event.preventDefault();
    });
}
