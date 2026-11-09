// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// One instance's panel: built from the page's template, its own tour inputs wired, its tours, facts, message and drawing kept current.
// Needs every reader, drawing/'s scripts, tour-legend.js and choosing/file-picking.js loaded first,
// and makeTranslationIcon from opening-files.js by the time a panel is built.

// The class that held the graph in the solver, and whether every two cities are joined: "CompleteMatrixGraph, complete".
function describeStorage(graph) {
    var completeness = graph.complete === null ? "completeness not given" : (graph.complete ? "complete" : "not complete");
    return graph.storage + ", " + completeness;
}

// Writes `text` in the panel's message line; `isProblem` colours it as an error.
function showPanelMessage(panel, text, isProblem) {
    var message = panel.element.querySelector(".panel-message");
    message.textContent = text;
    message.classList.toggle("problem", isProblem);
}

// Writes `text` into the panel's fact named `fact` (the data-fact of its <dd>).
function showFact(panel, fact, text) {
    panel.element.querySelector("[data-fact=" + fact + "]").textContent = text;
}

// Redraws the panel from its tours: the legend, then the tours in the drawing, every tour over the cities.
// Every graph is placed from its weights, and the line under the drawing says so.
function refreshPanel(panel) {
    fillTourLegend(panel);
    showTours(panel.drawing, panel.tours);
    panel.element.querySelector(".drawing-note").textContent = "placed in 3D from the distances (classical MDS), kept by springs as a city is dragged: the layout is not a map";
}

// Adds the tour `order`, already checked against the graph, under `label`, in the next colour of the palette.
function addTour(panel, label, order) {
    var palette = viewerSettings.tourPalette;
    panel.tours.push({
        label: label,
        order: order,
        length: tourLength(panel.graph, order),
        colour: palette[panel.coloursUsed % palette.length]
    });
    panel.coloursUsed++;
}

// Wires the panel's tour inputs: its + for .tour files, suggested or local, several at once, and the paste box's button.
// Each tour is checked as it comes; one refused is named in the message and not added.
function wireTourInputs(panel) {
    var element = panel.element;
    var refused = [];
    wireFileChooser(element.querySelector(".add-tours"), element.querySelector(".tour-file"), "tours", function (text, fileName) {
        addTour(panel, fileName, readTour(text, panel.graph));
    }, function (fileName, error) {
        refused.push(fileName + " refused: " + error.message + ".");
    }, function () {
        showPanelMessage(panel, refused.join(" "), refused.length > 0);
        refused = [];
        refreshPanel(panel);
    });
    element.querySelector(".add-pasted-tour").addEventListener("click", function () {
        var text = element.querySelector(".pasted-tour").value;
        var firstNumber = Number(element.querySelector("input[name=counting]:checked").value);
        try {
            addTour(panel, "pasted " + (panel.pastedCount + 1), readPastedTour(text, panel.graph, firstNumber));
            panel.pastedCount++;
            showPanelMessage(panel, "", false);
        } catch (error) {
            showPanelMessage(panel, "Pasted tour refused: " + error.message + ".", true);
        }
        refreshPanel(panel);
    });
}

// A new panel for `graph`, built from the template #instance-panel-template and drawn; the caller places it.
//   tours: {label, order, length, colour} in the order given; pastedCount numbers the pasted ones
function createInstancePanel(graph) {
    var template = document.getElementById("instance-panel-template");
    var panel = {
        // Imported, not cloned: a clone stays in the template's document, which the 3D build cannot draw into.
        element: document.importNode(template.content.firstElementChild, true),
        graph: graph,
        tours: [],
        pastedCount: 0,
        coloursUsed: 0
    };
    panel.element.querySelector(".panel-title").textContent = graph.name;
    if (graph.translatedFrom !== null) {
        var mark = panel.element.querySelector(".translated-mark");
        var said = "translated from " + graph.translatedFrom + " by TSPgraph";
        mark.appendChild(makeTranslationIcon());
        mark.setAttribute("aria-label", said);
        mark.dataset.tooltip = said;
        mark.hidden = false;
    }
    // Its grab handle moves it among the others, by dragging or by Alt and an arrow key (panel/reordering.js).
    panel.element.querySelector(".panel-grab").setAttribute("aria-label", "move " + graph.name + ": drag, or Alt and an arrow key");
    // Its x takes the whole panel out of the page.
    var remove = panel.element.querySelector(".panel-remove");
    remove.setAttribute("aria-label", "remove " + graph.name + " from the page");
    remove.title = "remove " + graph.name + " from the page";
    remove.addEventListener("click", function () {
        // Said first, while the panel is still in the page: its entry in the open files keeps it, to open again.
        panel.element.dispatchEvent(new CustomEvent("panel-closed", { bubbles: true }));
        panel.element.remove();
    });
    showFact(panel, "storage", describeStorage(graph));
    showFact(panel, "city-count", String(graph.vertexCount));
    showFact(panel, "layout", "placed in 3D from the weights; drag a city, the others follow");
    // Every weight, in the matrix beside the drawing, for every graph.
    var matrixArea = panel.element.querySelector(".matrix-area");
    drawWeightMatrix(matrixArea.querySelector(".matrix"), matrixArea.querySelector(".matrix-scale"),
        matrixArea.querySelector(".matrix-readout"), graph);
    wireTourInputs(panel);
    // Where its tours go and how they are named; the server gives the folder with the methods, below.
    showTourNaming(panel, null);
    // The solver's methods for this instance, every one at once.
    buildMethodList(panel);
    // The drawing in 3D: a city dragged pulls the others by the springs; "reset layout" undoes it, the view too.
    panel.drawing = createInstanceDrawing(panel.element.querySelector(".drawing"), graph);
    panel.element.querySelector(".reset-layout").addEventListener("click", function () {
        resetDrawing(panel.drawing);
    });
    refreshPanel(panel);
    return panel;
}
