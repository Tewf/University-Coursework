// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the graph and tour inputs and the paste box feed the readers, whose result fills the facts, the message and the drawing.
// Loaded last, after every other script of the page.

// What the page has been given so far. readLastTour reads the last tour given,
// file or paste, against the graph; tourSource says which one it was.
var loaded = { graph: null, readLastTour: null, tourSource: "none yet" };

// Hands viewerSettings.colours to page.css as --colour-<kind>, so no colour is written twice.
function applyColours() {
    Object.keys(viewerSettings.colours).forEach(function (kind) {
        document.documentElement.style.setProperty("--colour-" + kind, viewerSettings.colours[kind]);
    });
}

// Writes `text` in the message line; `isProblem` colours it as an error.
function showMessage(text, isProblem) {
    var message = document.getElementById("message");
    message.textContent = text;
    message.classList.toggle("problem", isProblem);
}

// What a graph's coordinates are, in words: geographic, on a plane, or none.
function describeCoordinates(graph) {
    if (graph.coordinates === null) {
        return "none: weights only";
    }
    return graph.geographic ? "geographic: latitude, longitude" : "on a plane: x, y";
}

// Fills the facts from `graph` (null: none yet), the tour's source and `lengthText`.
function showFacts(graph, lengthText) {
    document.getElementById("instance-name").textContent = graph !== null ? graph.name : "-";
    document.getElementById("city-count").textContent = graph !== null ? String(graph.vertexCount) : "-";
    document.getElementById("coordinates-kind").textContent = graph !== null ? describeCoordinates(graph) : "-";
    document.getElementById("tour-source").textContent = loaded.tourSource;
    document.getElementById("tour-length").textContent = lengthText;
}

// Redraws everything from `loaded`: the instance alone, or the last tour over it once it
// is known to belong; a tour that does not belong is named in the message and not drawn.
function refresh() {
    var drawing = document.getElementById("drawing");
    var graph = loaded.graph;
    var order = null;
    showMessage("", false);
    if (graph === null) {
        showFacts(null, "-");
        drawing.replaceChildren();
        if (loaded.readLastTour !== null) {
            showMessage("Now pick the graph file of the instance this tour was written for.", false);
        }
        return;
    }
    if (loaded.readLastTour !== null) {
        try {
            order = loaded.readLastTour(graph);
        } catch (error) {
            showFacts(graph, "-");
            drawing.replaceChildren();
            showMessage("Tour refused: " + error.message + ".", true);
            return;
        }
    }
    showFacts(graph, order !== null ? String(tourLength(graph, order)) : "no tour yet");
    if (!drawInstance(drawing, graph, order)) {
        showMessage(graph.name + " has weights only, no coordinates: its drawing waits for the placement "
            + "commit, which will place the cities from their distances.", false);
    }
}

// Reads the file picked in `input` as text, hands it to `use`, then redraws;
// a file `use` refuses is named in the message with the reason.
function whenPicked(input, use) {
    input.addEventListener("change", function () {
        if (input.files.length === 0) {
            return;
        }
        var name = input.files[0].name;
        input.files[0].text().then(function (text) { use(text, name); }).then(refresh).catch(function (error) {
            showMessage(name + " refused: " + error.message + ".", true);
        });
    });
}

applyColours();
whenPicked(document.getElementById("graph-file"), function (text) {
    loaded.graph = null;
    showFacts(null, "-");
    document.getElementById("drawing").replaceChildren();
    loaded.graph = readGraphFile(text);
});
whenPicked(document.getElementById("tour-file"), function (text, name) {
    loaded.readLastTour = function (graph) { return readTour(text, graph); };
    loaded.tourSource = "file " + name;
});
// The Draw button: the pasted text becomes the last tour given, counted as the choice beside it says.
document.getElementById("draw-pasted-tour").addEventListener("click", function () {
    var text = document.getElementById("pasted-tour").value;
    var firstNumber = Number(document.querySelector("input[name=counting]:checked").value);
    loaded.readLastTour = function (graph) { return readPastedTour(text, graph, firstNumber); };
    loaded.tourSource = "pasted by hand";
    refresh();
});
