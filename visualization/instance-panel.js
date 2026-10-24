// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// One instance's panel: built from the page's template, its own tour inputs wired, its facts, message and drawing kept current.
// Needs every reader, instance-drawing.js and file-picking.js loaded first.

// What a graph's coordinates are, in words: geographic, on a plane, or none.
function describeCoordinates(graph) {
    if (graph.coordinates === null) {
        return "none: weights only";
    }
    return graph.geographic ? "geographic: latitude, longitude" : "on a plane: x, y";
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

// Redraws the panel from its state: the instance alone, or the last tour over it once it
// is known to belong; a tour that does not belong is named in the message and not drawn.
function refreshPanel(panel) {
    var drawing = panel.element.querySelector(".drawing");
    var order = null;
    showPanelMessage(panel, "", false);
    showFact(panel, "tour-source", panel.tourSource);
    if (panel.readLastTour !== null) {
        try {
            order = panel.readLastTour(panel.graph);
        } catch (error) {
            showFact(panel, "tour-length", "-");
            drawing.replaceChildren();
            showPanelMessage(panel, "Tour refused: " + error.message + ".", true);
            return;
        }
    }
    showFact(panel, "tour-length", order !== null ? String(tourLength(panel.graph, order)) : "no tour yet");
    if (!drawInstance(drawing, panel.graph, order)) {
        showPanelMessage(panel, panel.graph.name + " has weights only, no coordinates: its drawing waits for the "
            + "placement commit, which will place the cities from their distances.", false);
    }
}

// Wires the panel's tour inputs: picked .tour files, and the paste box's Draw button.
// Whichever tour was given last, file or paste, is the one drawn.
function wireTourInputs(panel) {
    var element = panel.element;
    whenFilesPicked(element.querySelector(".tour-file"), function (text, fileName) {
        panel.readLastTour = function (graph) { return readTour(text, graph); };
        panel.tourSource = "file " + fileName;
    }, function (fileName, error) {
        showPanelMessage(panel, fileName + " refused: " + error.message + ".", true);
    }, function () {
        refreshPanel(panel);
    });
    element.querySelector(".draw-pasted-tour").addEventListener("click", function () {
        var text = element.querySelector(".pasted-tour").value;
        var firstNumber = Number(element.querySelector("input[name=counting]:checked").value);
        panel.readLastTour = function (graph) { return readPastedTour(text, graph, firstNumber); };
        panel.tourSource = "pasted by hand";
        refreshPanel(panel);
    });
}

// A new panel for `graph`, built from the template #instance-panel-template and drawn; the caller places it.
function createInstancePanel(graph) {
    var template = document.getElementById("instance-panel-template");
    var panel = {
        element: template.content.firstElementChild.cloneNode(true),
        graph: graph,
        readLastTour: null,
        tourSource: "none yet"
    };
    panel.element.querySelector(".panel-title").textContent = graph.name;
    showFact(panel, "city-count", String(graph.vertexCount));
    showFact(panel, "coordinates-kind", describeCoordinates(graph));
    wireTourInputs(panel);
    refreshPanel(panel);
    return panel;
}
