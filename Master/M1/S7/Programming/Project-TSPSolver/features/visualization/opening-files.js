// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// What becomes of each file chosen in the instances +, told in its entry: a graph opens its panel, a .tsp is translated
// first when served, a .tour opens with its instance.
// Needs reading/, panel/instance-panel.js and panel/open-files.js loaded first.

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
    }).catch(function (error) {
        setOpenFileStatus(entry, "not translated", fileName + " not translated: " + error.message, true);
    }).then(function () {
        entry.element.classList.remove("is-translating");
    });
}

// The instances a tour may belong to, in order: the name in its NAME, then its file's, each without the extension,
// as it is and then without its method, "berlin52-trivial" then "berlin52" (reading/tour-instance-names.js).
function tourInstanceNames(text, fileName) {
    var named = readSpecification(text, function (keyword) { return keyword === "TOUR_SECTION"; }).entries.NAME;
    var candidates = [];
    [named, fileName].filter(Boolean).map(instanceKey).forEach(function (name) {
        candidates = candidates.concat(instanceNameCandidates(name));
    });
    return candidates.filter(function (name, index) { return candidates.indexOf(name) === index; });
}

// Adds the tour `text` to the open panel of `entry`, brings it into view, and says so; true when it was added.
// A tour refused is said instead.
function addTourToEntry(entry, text, fileName) {
    try {
        addTour(entry.panel, fileName, readTour(text, entry.panel.graph));
        refreshPanel(entry.panel);
        showOpenFile(entry);
        setOpenFileStatus(entry, "open", fileName + " added to " + entry.key, false);
        return true;
    } catch (error) {
        setOpenFileStatus(entry, "open", fileName + " refused: " + error.message, true);
        return false;
    }
}

// Asks the server for the provided instances of `names`, one after the other, until one is found: resolves
// with the first translated, rejects when none is.
function translateFirstInstance(names) {
    return names.reduce(function (previous, name) {
        return previous.catch(function () { return requestInstanceTranslation(name); });
    }, Promise.reject(new Error("no instance of that name")));
}

// A tour chosen in the instances +: added to its instance's panel when one is open; served, the provided
// instance of its name found and translated, its panel opened with the tour in it; otherwise said plainly.
function openTourOfInstance(text, fileName) {
    var names = tourInstanceNames(text, fileName);
    var refusal = fileName + ": a tour of " + names[0] + ": no instance of that name; open its graph or .tsp first";
    var open = names.map(findOpenFile).find(function (entry) { return entry !== null && entry.panel !== null; });
    if (open !== undefined) {
        addTourToEntry(open, text, fileName);
        return;
    }
    var entry = openFileEntry(names[0], fileName);
    if (!pageIsServed()) {
        setOpenFileStatus(entry, "no instance open", refusal, true);
        return;
    }
    setOpenFileStatus(entry, "finding", "finding the instance of " + fileName + " under solution/TSP-instances/", false);
    translateFirstInstance(names).then(function (translated) {
        openGraphInEntry(entry, translated.graph);
        if (addTourToEntry(entry, text, fileName)) {
            setOpenFileStatus(entry, "translated", "translated: the graph file is " + translated.path + "; " + fileName + " added", false);
        }
    }).catch(function (error) {
        setOpenFileStatus(entry, "no instance", error.message === olderServerSentence ? fileName + ": " + error.message : refusal, true);
    });
}

// A file chosen that the graph reader refused with `error`, `text` being its content:
//   not a graph file, a .tsp: translated here when the page is served, otherwise how to translate it
//   not a graph file, anything else: "not supported format"
//   a graph file that does not fit the format: what is wrong with it
//   a .tour: opened with its instance, by openTourOfInstance
function openRefusedFile(fileName, error, text) {
    if (error.isNotAGraphFile === true && /\.tour$/i.test(fileName)) {
        openTourOfInstance(text, fileName);
        return;
    }
    if (error.isNotAGraphFile === true && /\.tsp$/i.test(fileName)) {
        if (pageIsServed()) {
            translateIntoEntry(text, fileName);
            return;
        }
        setOpenFileStatus(openFileEntry(instanceKey(fileName), fileName), "not a graph file yet", fileName
            + ": not a graph file yet: put it in features/visualization/graphs/ and run node features/visualization/solver-bridge/translate-to-graphs.js,"
            + " or open the page with node features/visualization/solver-bridge/serve-page.js to translate it here", false);
        return;
    }
    var entry = openFileEntry(fileName, fileName);
    if (error.isNotAGraphFile === true) {
        setOpenFileStatus(entry, "not supported format", fileName + ": not supported format", true);
        return;
    }
    setOpenFileStatus(entry, "does not fit", fileName + ": a graph file that does not fit the format: " + error.message + ".", true);
}
