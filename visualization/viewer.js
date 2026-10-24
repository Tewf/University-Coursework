// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the colours, and the graph-file input that adds one panel per instance.
// Loaded last, after every other script of the page.

// Hands viewerSettings.colours to page.css as --colour-<kind>, so no colour is written twice.
function applyColours() {
    Object.keys(viewerSettings.colours).forEach(function (kind) {
        document.documentElement.style.setProperty("--colour-" + kind, viewerSettings.colours[kind]);
    });
}

// Adds the panels of the graph files picked, in the order picked; the refused ones are named in the page's bar.
function wireGraphInput() {
    var refused = [];
    whenFilesPicked(document.getElementById("graph-files"), function (text) {
        var panel = createInstancePanel(readGraphFile(text));
        document.getElementById("panels").appendChild(panel.element);
    }, function (fileName, error) {
        refused.push(fileName + " refused: " + error.message + ".");
    }, function () {
        var message = document.getElementById("page-message");
        message.textContent = refused.join(" ");
        message.classList.toggle("problem", refused.length > 0);
        refused = [];
    });
}

applyColours();
wireGraphInput();
