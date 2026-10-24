// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Fills a panel's legend: one row per tour, with its colour, its label, its length and a button that removes it.
// Calls refreshPanel, from instance-panel.js, when a tour is removed.

// Replaces the rows of the panel's .legend with one row per tour, built from #legend-row-template.
function fillTourLegend(panel) {
    var legend = panel.element.querySelector(".legend");
    var template = document.getElementById("legend-row-template");
    legend.replaceChildren();
    panel.tours.forEach(function (tour) {
        var row = template.content.firstElementChild.cloneNode(true);
        row.querySelector(".legend-swatch").style.background = tour.colour;
        row.querySelector(".legend-label").textContent = tour.label;
        row.querySelector(".legend-length").textContent = String(tour.length);
        var remove = row.querySelector(".legend-remove");
        remove.setAttribute("aria-label", "remove " + tour.label);
        remove.addEventListener("click", function () {
            panel.tours.splice(panel.tours.indexOf(tour), 1);
            refreshPanel(panel);
        });
        legend.appendChild(row);
    });
}
