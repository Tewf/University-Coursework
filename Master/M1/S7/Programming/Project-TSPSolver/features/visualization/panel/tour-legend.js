// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Fills a panel's legend: one entry per tour, its colour, its short name and its length, and an x that removes it.
// Calls refreshPanel, from instance-panel.js, when a tour is removed, and highlightTour, from drawing/tour-styling.js.

// The folders of `label`, a tour's path or file name, and its name without them and without ".tour":
// "out/tours/coord/berlin52.tour" gives {folders: ["out", "tours", "coord"], name: "berlin52"}; "pasted 1" stays itself.
function splitTourLabel(label) {
    var parts = label.split(/[\\/]/);
    return { folders: parts.slice(0, -1), name: parts[parts.length - 1].replace(/\.tour$/i, "") };
}

// The names `tours` show in the legend, in order: each its short name; where two or more share one, each
// gets its folder in brackets, "berlin52 (coord)", or, where that does not tell them apart, its rank, "berlin52 (2)".
function legendNames(tours) {
    var labels = tours.map(function (tour) { return splitTourLabel(tour.label); });
    return labels.map(function (label) {
        var namesakes = labels.filter(function (other) { return other.name === label.name; });
        if (namesakes.length === 1) {
            return label.name;
        }
        var folder = label.folders[label.folders.length - 1];
        var folderTells = folder !== undefined && namesakes.every(function (other) {
            return other === label || other.folders[other.folders.length - 1] !== folder;
        });
        return label.name + " (" + (folderTells ? folder : namesakes.indexOf(label) + 1) + ")";
    });
}

// Replaces the rows of the panel's .legend with one row per tour, built from #legend-row-template:
// the short name shown, the full label, as given, in the tooltip and in what a screen reader says.
function fillTourLegend(panel) {
    var legend = panel.element.querySelector(".legend");
    var template = document.getElementById("legend-row-template");
    var names = legendNames(panel.tours);
    legend.replaceChildren();
    panel.tours.forEach(function (tour, index) {
        var row = document.importNode(template.content.firstElementChild, true);
        var entry = row.querySelector(".legend-entry");
        row.querySelector(".legend-swatch").style.background = tour.colour;
        row.querySelector(".legend-label").textContent = names[index];
        row.querySelector(".legend-length").textContent = String(tour.length);
        entry.title = tour.label;
        entry.setAttribute("aria-label", tour.label + ", length " + tour.length);
        // Hovered or focused, the entry has its tour stand out in the drawing, the others fading.
        ["pointerenter", "focus"].forEach(function (name) {
            entry.addEventListener(name, function () { highlightTour(panel.drawing, index); });
        });
        ["pointerleave", "blur"].forEach(function (name) {
            entry.addEventListener(name, function () { highlightTour(panel.drawing, null); });
        });
        var remove = row.querySelector(".legend-remove");
        remove.setAttribute("aria-label", "remove " + tour.label);
        remove.title = "remove " + tour.label;
        remove.addEventListener("click", function () {
            panel.tours.splice(panel.tours.indexOf(tour), 1);
            refreshPanel(panel);
        });
        legend.appendChild(row);
    });
}
