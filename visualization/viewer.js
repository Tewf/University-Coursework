// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Wires the page together: the colours, and the graph-file input that adds one panel per instance, or a notice per refused file.
// Loaded last, after every other script of the page.

// Hands viewerSettings.colours to page.css as --colour-<kind>, so no colour is written twice.
function applyColours() {
    Object.keys(viewerSettings.colours).forEach(function (kind) {
        document.documentElement.style.setProperty("--colour-" + kind, viewerSettings.colours[kind]);
    });
}

// What to tell about a picked file that is not a graph file: a .tsp can become one, anything else cannot.
function adviceForNotAGraphFile(fileName) {
    if (/\.tsp$/i.test(fileName)) {
        return "not a graph file yet: put it in visualization/graphs/ and run node visualization/graphs/translate-to-graphs.js";
    }
    return "not supported format";
}

// A notice, in place of the panel a refused file would have had: its name and what to do about it.
function refusedFileNotice(fileName, error) {
    var notice = document.getElementById("refused-file-template").content.firstElementChild.cloneNode(true);
    notice.querySelector(".refused-file-name").textContent = fileName;
    notice.querySelector(".refused-file-message").textContent = error.isNotAGraphFile === true
        ? adviceForNotAGraphFile(fileName) : "a graph file that does not fit the format: " + error.message + ".";
    return notice;
}

// Adds, in the order picked, a panel per graph file and a notice per file refused.
function wireGraphInput() {
    var panels = document.getElementById("panels");
    whenFilesPicked(document.getElementById("graph-files"), function (text) {
        panels.appendChild(createInstancePanel(readGraphFile(text)).element);
    }, function (fileName, error) {
        panels.appendChild(refusedFileNotice(fileName, error));
    }, function () {});
}

applyColours();
wireGraphInput();
