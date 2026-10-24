// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Reorders the open files, and their panels with them: an entry or a panel's grab handle dragged, or Alt and an arrow key.
// Needs open-files.js loaded first.

// How far the pointer travels before a press on an entry becomes a drag rather than a click, in CSS pixels.
var dragThreshold = 6;
// Set while a drag ends, so the click that follows it does not also open the entry's panel.
var reorderJustDragged = false;

// The entry that `element`, an entry of the list or a panel's handle, stands for; null for anything else.
function openFileUnder(element) {
    var item = element.closest(".open-file");
    if (item !== null) {
        return openFiles.find(function (entry) { return entry.element === item; }) || null;
    }
    var panel = element.closest(".instance-panel");
    return panel !== null ? openFileOfPanel(panel) : null;
}

// Where a drag let go at (x, y) puts the entry: before or after the entry, or the panel, under the pointer,
// by which half of it the pointer is in. -1 when the pointer is over neither.
function dropPlace(x, y) {
    var under = document.elementFromPoint(x, y);
    var target = under === null ? null : openFileUnder(under);
    if (target === null) {
        return -1;
    }
    var inList = under.closest(".open-file") !== null;
    var box = (inList ? target.element : target.panel.element).getBoundingClientRect();
    var after = inList ? x > box.left + box.width / 2 : y > box.top + box.height / 2;
    return openFiles.indexOf(target) + (after ? 1 : 0);
}

// Wires dragging on everything that matches `selector`, an entry of the list or a panel's handle.
function wireReorderDrag(selector) {
    var drag = null;
    document.addEventListener("pointerdown", function (event) {
        reorderJustDragged = false;
        var source = event.target.closest(selector);
        if (source !== null && event.button === 0) {
            drag = { entry: openFileUnder(source), source: source, x: event.clientX, y: event.clientY, moving: false };
        }
    });
    document.addEventListener("pointermove", function (event) {
        if (drag !== null && !drag.moving && Math.hypot(event.clientX - drag.x, event.clientY - drag.y) > dragThreshold) {
            drag.moving = true;
            drag.source.setPointerCapture(event.pointerId);
            document.body.classList.add("is-reordering");
        }
    });
    document.addEventListener("pointerup", function (event) {
        if (drag !== null && drag.moving) {
            var place = dropPlace(event.clientX, event.clientY);
            var from = openFiles.indexOf(drag.entry);
            if (place >= 0) {
                moveOpenFile(drag.entry, place > from ? place - 1 : place);
            }
            reorderJustDragged = true;
            document.body.classList.remove("is-reordering");
        }
        drag = null;
    });
}

// Alt and an arrow key on a focused entry or handle move it one place: up or left earlier, down or right later.
// The focus stays on what was moved.
function wireReorderKeys(selector) {
    document.addEventListener("keydown", function (event) {
        var source = event.target.closest(selector);
        var step = { ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1 }[event.key];
        if (source === null || !event.altKey || step === undefined) {
            return;
        }
        event.preventDefault();
        var entry = openFileUnder(source);
        moveOpenFile(entry, openFiles.indexOf(entry) + step);
        source.focus();
    });
}

// A drag's own click is not a choice: it opens no panel.
document.addEventListener("click", function (event) {
    if (reorderJustDragged) {
        reorderJustDragged = false;
        event.stopPropagation();
        event.preventDefault();
    }
}, true);
wireReorderDrag(".open-file-button, .panel-grab");
wireReorderKeys(".open-file-button, .panel-grab");
