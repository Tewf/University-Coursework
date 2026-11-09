// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Solves a panel's instance from the page: a method's row asks where the tour goes, the server runs the solver, a
// notice says so, then the tour joins the panel once written, or the notice says why not, in plain words.
// Needs reading/, panel/instance-panel.js loaded first; method-list.js wires each row that can run through wireSolveRow.

// Adds to the panel's notices one saying `text`, a problem when `isProblem`, with an x that takes it away; returns it.
function addPanelNotice(panel, text, isProblem) {
    var notice = document.importNode(document.getElementById("panel-notice-template").content.firstElementChild, true);
    notice.querySelector(".panel-notice-dismiss").addEventListener("click", function () { notice.remove(); });
    panel.element.querySelector(".panel-notices").appendChild(notice);
    sayInNotice(notice, text, isProblem);
    return notice;
}

// Has `notice` say `text`, a problem when `isProblem`; its x says what it takes away.
function sayInNotice(notice, text, isProblem) {
    notice.querySelector(".panel-notice-text").textContent = text;
    notice.classList.toggle("problem", isProblem);
    notice.querySelector(".panel-notice-dismiss").setAttribute("aria-label", "dismiss: " + text);
}

// Solves the panel's instance with `method`, the tour written to `output`: a notice while the solver runs, then the
// tour added to the panel, as any tour is, and "written to <path>"; or the reason it was not.
function solvePanel(panel, method, output) {
    var name = panel.graph.name;
    var notice = addPanelNotice(panel, "solving " + name + " with " + method, false);
    requestSolve(panel.graph.translatedFrom || name, method, output).then(function (reply) {
        addTour(panel, reply.path, readTour(reply.text, panel.graph));
        refreshPanel(panel);
        sayInNotice(notice, "written to " + reply.path, false);
    }).catch(function (error) {
        sayInNotice(notice, name + " with " + method + ": " + error.message, true);
    });
}

// The recommended file of the tour of the panel's instance by `method`, in `folder`: the name TSPsolver gives,
// <instance>-<method>.tour, the one by which a tour finds its instance again (reading/tour-instance-names.js).
function recommendedTourPath(panel, folder, method) {
    return folder + panel.graph.name + "-" + method + ".tour";
}

// Says under the panel's "Tours" where its tours go and how they are named, the default: `folder`, the server's
// out/tours/<folder>/ for this instance, or null when it is not known (the page opened from the file).
function showTourNaming(panel, folder) {
    panel.element.querySelector(".tours-naming").textContent = "Recommended, and the default of a solve: "
        + recommendedTourPath(panel, folder || "out/tours/<folder>/", "<method>")
        + ", as TSPsolver names it; a tour named so finds this instance by its name.";
}

// Wires the row `row` of the method `method` to solve with it: its "solve" opens a small field under it for where the
// tour goes, prefilled with the recommended file in `folder`; another file or a folder typed there is kept as typed,
// and in a folder TSPsolver names the file itself, the same way. "run", or Enter in the field, starts it.
function wireSolveRow(panel, row, method, folder) {
    var open = row.querySelector(".solve-open");
    var field = row.querySelector(".solve-output");
    var start = function () { solvePanel(panel, method, field.value.trim()); };
    open.hidden = false;
    open.setAttribute("aria-label", "solve with " + method);
    row.querySelector(".solve-start").setAttribute("aria-label", "run " + method);
    field.value = recommendedTourPath(panel, folder, method);
    open.addEventListener("click", function () {
        row.querySelector(".solve-form").hidden = false;
        field.focus();
    });
    row.querySelector(".solve-start").addEventListener("click", start);
    field.addEventListener("keydown", function (event) {
        // The panel is a form: Enter here would send it, and reload the page.
        if (event.key === "Enter") {
            event.preventDefault();
            start();
        }
    });
}
