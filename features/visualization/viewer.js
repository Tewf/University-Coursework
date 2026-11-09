// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Wires the page together: the colours, the guide, the bar's + whose files open in the list of open files, and,
// served, the notice at the top when the server is older than the page.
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

// Served, asks once whether the server runs this page's code; when not, says so at the top, once, in plain words.
function warnOfAnOlderServer() {
    if (!pageIsServed()) {
        return;
    }
    serverRunsThisPage().catch(function (error) {
        var notice = document.getElementById("server-older");
        notice.textContent = "Careful: " + error.message + ".";
        notice.hidden = false;
        document.documentElement.style.setProperty("--server-older-height", notice.offsetHeight + "px");
    });
}

applyColours();
wireGuide();
wireGraphInput();
warnOfAnOlderServer();
