// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the file inputs and the paste box feed the readers, whose result fills the facts, the message and the drawing.
// Loaded last, after every other script of the page.

// What the page has been given so far. readLastTour reads the last tour given,
// file or paste, against an instance; tourSource says which one it was.
var loaded = { instance: null, readLastTour: null, tourSource: "none yet" };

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

// Fills the facts from `instance` (null: none yet), the tour's source and `lengthText`.
function showFacts(instance, lengthText) {
    document.getElementById("instance-name").textContent = instance !== null ? instance.name : "-";
    document.getElementById("city-count").textContent = instance !== null ? String(instance.cityCount) : "-";
    document.getElementById("weight-type").textContent = instance !== null ? instance.weightType : "-";
    document.getElementById("tour-source").textContent = loaded.tourSource;
    document.getElementById("tour-length").textContent = lengthText;
}

// Redraws everything from `loaded`: the instance alone, or the last tour over it once it
// is known to belong; a tour that does not belong is named in the message and not drawn.
function refresh() {
    var drawing = document.getElementById("drawing");
    var instance = loaded.instance;
    var order = null;
    showMessage("", false);
    if (instance === null) {
        showFacts(null, "-");
        drawing.replaceChildren();
        if (loaded.readLastTour !== null) {
            showMessage("Now pick the .tsp this tour was written for.", false);
        }
        return;
    }
    if (loaded.readLastTour !== null) {
        try {
            order = loaded.readLastTour(instance);
        } catch (error) {
            showFacts(instance, "-");
            drawing.replaceChildren();
            showMessage("Tour refused: " + error.message + ".", true);
            return;
        }
    }
    showFacts(instance, order !== null ? String(tourLength(instance, order)) : "no tour yet");
    if (!drawInstance(drawing, instance, order)) {
        showMessage(instance.name + " gives distances only, no coordinates: its cities cannot be drawn "
            + "until the page learns to place them from the distances, its next step.", false);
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
whenPicked(document.getElementById("instance-file"), function (text) {
    loaded.instance = null;
    showFacts(null, "-");
    document.getElementById("drawing").replaceChildren();
    loaded.instance = readInstance(text);
});
whenPicked(document.getElementById("tour-file"), function (text, name) {
    loaded.readLastTour = function (instance) { return readTour(text, instance); };
    loaded.tourSource = "file " + name;
});
// The Draw button: the pasted text becomes the last tour given, counted as the choice beside it says.
document.getElementById("draw-pasted-tour").addEventListener("click", function () {
    var text = document.getElementById("pasted-tour").value;
    var firstNumber = Number(document.querySelector("input[name=counting]:checked").value);
    loaded.readLastTour = function (instance) { return readPastedTour(text, instance, firstNumber); };
    loaded.tourSource = "pasted by hand";
    refresh();
});
