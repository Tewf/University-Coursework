// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Remembers, in this browser only, which files were opened and when, so the suggestions can put them first.
// The browser may refuse its storage (a private window, storage blocked): then nothing is remembered, and nothing breaks.

var openedHistoryKey = "tsp-tour-viewer-opened";

// A file's name without its folders: a tour suggested as "coord/burma14.tour" and picked locally as
// "burma14.tour" is the same file to remember.
function openedName(fileName) {
    return fileName.split("/").pop();
}

// When each file of `kind` ("graphs" or "tours") was last opened in this browser: {name: time in ms}.
function openedTimes(kind) {
    try {
        var all = JSON.parse(window.localStorage.getItem(openedHistoryKey) || "{}");
        return all[kind] || {};
    } catch (error) {
        return {};
    }
}

// The time `fileName` of `kind` was last opened in this browser, or 0 for never.
function openedTime(kind, fileName) {
    return openedTimes(kind)[openedName(fileName)] || 0;
}

// Remembers that `fileName` of `kind` was opened now.
function rememberOpened(kind, fileName) {
    try {
        var all = JSON.parse(window.localStorage.getItem(openedHistoryKey) || "{}");
        all[kind] = all[kind] || {};
        all[kind][openedName(fileName)] = Date.now();
        window.localStorage.setItem(openedHistoryKey, JSON.stringify(all));
    } catch (error) {
        // Storage refused: the suggestions keep the server's order.
    }
}
