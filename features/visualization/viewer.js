// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Wires the page together: the colours, and the bar's + whose files open in the list of open files.
// Loaded last, after every other script of the page.

// Hands viewerSettings.colours to page.css as --colour-<kind>, so no colour is written twice.
function applyColours() {
    Object.keys(viewerSettings.colours).forEach(function (kind) {
        document.documentElement.style.setProperty("--colour-" + kind, viewerSettings.colours[kind]);
    });
}

// The + of the bar chooses instance files, suggested or local; each opens in its entry of the open files.
function wireGraphInput() {
    wireFileChooser(document.getElementById("add-instances"), document.getElementById("graph-files"), "graphs", function (text, fileName) {
        openGraph(readGraphFile(text), fileName);
    }, openRefusedFile, function () {});
}

applyColours();
wireGraphInput();
