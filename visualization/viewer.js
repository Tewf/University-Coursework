// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the colours, and the graph-file input that adds one panel per instance, or a notice per refused file.
// Loaded last, after every other script of the page.

// Hands viewerSettings.colours to page.css as --colour-<kind>, so no colour is written twice.
function applyColours() {
    Object.keys(viewerSettings.colours).forEach(function (kind) {
        document.documentElement.style.setProperty("--colour-" + kind, viewerSettings.colours[kind]);
    });
}

// The + of the bar opens the picker; then, in the order picked, a panel per graph file and a notice per file refused.
function wireGraphInput() {
    var panels = document.getElementById("panels");
    openPickerFrom(document.getElementById("add-instances"), document.getElementById("graph-files"));
    whenFilesPicked(document.getElementById("graph-files"), function (text) {
        panels.appendChild(createInstancePanel(readGraphFile(text)).element);
    }, function (fileName, error, text) {
        panels.appendChild(fileNotice(fileName, error, text));
    }, function () {});
}

applyColours();
wireGraphInput();
