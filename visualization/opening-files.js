// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Opens each instance file chosen, told in its entry of the open files: a graph into its panel, a .tsp translated first when served.
// Needs reading/, choosing/opened-history.js, panel/instance-panel.js and panel/open-files.js loaded first.

// A copy of the translation icon, the page-and-arrow drawn once in #translation-icon-template:
// beside a translated graph's name in its panel, and in its entry while it is translated.
function makeTranslationIcon() {
    return document.getElementById("translation-icon-template").content.firstElementChild.cloneNode(true);
}

// The instance a file holds, before it is read: the file's name without its extension, as TSPgraph names it.
function instanceKey(fileName) {
    return fileName.replace(/\.[^.]*$/, "");
}

// Opens `graph`, read from `source`, in the entry of its name: chosen twice, it keeps one entry and one panel.
function openGraph(graph, source) {
    var entry = openFileEntry(graph.name, source);
    var wasOpen = entry.panel !== null;
    openGraphInEntry(entry, graph);
    setOpenFileStatus(entry, "open", source + (wasOpen ? ": already open, its panel brought into view" : ": opened"), false);
}

// Served: the server translates the .tsp `text`, then its graph opens in the same entry; translated twice,
// the entry is updated, never doubled.
function translateIntoEntry(text, fileName) {
    var entry = openFileEntry(instanceKey(fileName), fileName);
    entry.element.querySelector(".open-file-icon").replaceChildren(makeTranslationIcon());
    entry.element.classList.add("is-translating");
    setOpenFileStatus(entry, "translating", "translating " + fileName + " through TSPgraph", false);
    requestTranslation(text, fileName).then(function (translated) {
        openGraphInEntry(entry, translated.graph);
        setOpenFileStatus(entry, "translated", "translated: the graph file is " + translated.path, false);
        rememberOpened("graphs", translated.path);
    }).catch(function (error) {
        setOpenFileStatus(entry, "not translated", fileName + " not translated: " + error.message, true);
    }).then(function () {
        entry.element.classList.remove("is-translating");
    });
}

// A file chosen that the graph reader refused with `error`, `text` being its content:
//   not a graph file, a .tsp: translated here when the page is served, otherwise how to translate it
//   not a graph file, anything else: "not supported format"
//   a graph file that does not fit the format: what is wrong with it
function openRefusedFile(fileName, error, text) {
    if (error.isNotAGraphFile === true && /\.tsp$/i.test(fileName)) {
        if (pageIsServed()) {
            translateIntoEntry(text, fileName);
            return;
        }
        setOpenFileStatus(openFileEntry(instanceKey(fileName), fileName), "not a graph file yet", fileName
            + ": not a graph file yet: put it in visualization/graphs/ and run node visualization/solver-bridge/translate-to-graphs.js,"
            + " or open the page with node visualization/solver-bridge/serve-page.js to translate it here", false);
        return;
    }
    var entry = openFileEntry(fileName, fileName);
    if (error.isNotAGraphFile === true) {
        setOpenFileStatus(entry, "not supported format", fileName + ": not supported format", true);
        return;
    }
    setOpenFileStatus(entry, "does not fit", fileName + ": a graph file that does not fit the format: " + error.message + ".", true);
}
