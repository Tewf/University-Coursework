// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the two file inputs feed the reader, whose result fills the facts, the message and the drawing.
// Loaded last, after every other script of the page.

// What the two file inputs hold so far; null until a file is picked.
var loaded = { instance: null, tourText: null };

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

// Fills the facts: name, number of cities, weight type, tour length ("-" for what is not known).
function showFacts(instance, length) {
    document.getElementById("instance-name").textContent = instance !== null ? instance.name : "-";
    document.getElementById("city-count").textContent = instance !== null ? String(instance.cityCount) : "-";
    document.getElementById("weight-type").textContent = instance !== null ? instance.weightType : "-";
    document.getElementById("tour-length").textContent = length !== null ? String(length) : "-";
}

// Redraws everything from `loaded`: the instance alone, or the tour over it once it is
// known to belong; a tour that does not belong is named in the message and not drawn.
function refresh() {
    var drawing = document.getElementById("drawing");
    var instance = loaded.instance;
    var order = null;
    showMessage("", false);
    if (instance !== null && loaded.tourText !== null) {
        try {
            order = readTour(loaded.tourText, instance);
        } catch (error) {
            showFacts(instance, null);
            drawing.replaceChildren();
            showMessage("Tour refused: " + error.message + ".", true);
            return;
        }
    } else if (loaded.tourText !== null) {
        showMessage("Now pick the .tsp this tour was written for.", false);
    }
    showFacts(instance, order !== null ? tourLength(instance, order) : null);
    if (instance === null) {
        return;
    }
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
        input.files[0].text().then(use).then(refresh).catch(function (error) {
            showMessage(input.files[0].name + " refused: " + error.message + ".", true);
        });
    });
}

applyColours();
whenPicked(document.getElementById("instance-file"), function (text) {
    loaded.instance = null;
    showFacts(null, null);
    document.getElementById("drawing").replaceChildren();
    loaded.instance = readInstance(text);
});
whenPicked(document.getElementById("tour-file"), function (text) {
    loaded.tourText = text;
});
