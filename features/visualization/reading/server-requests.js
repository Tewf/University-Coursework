// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The page's requests to its own server, solver-bridge/serve-page.js: the page's only fetch() calls, to its own origin.
// Needs graph-file-reader.js loaded first.

// True when the page came from its own server, which can translate, list and copy; false when it was opened from the file.
function pageIsServed() {
    return window.location.protocol === "http:";
}

// The server's JSON answer to `request`, a fetch() promise; rejects with the server's reason when it refuses.
function serverAnswer(request) {
    return request.then(function (response) {
        return response.json().then(function (reply) {
            if (!response.ok) {
                throw new Error(reply.error);
            }
            return reply;
        });
    });
}

// Sends the .tsp `text`, named `fileName`, to /translate. Resolves to {path, graph}: the graph file's path
// in the project, and the graph read as a chosen graph file is; rejects with the server's reason.
function requestTranslation(text, fileName) {
    return serverAnswer(fetch("/translate?name=" + encodeURIComponent(fileName), {
        method: "POST", headers: { "Content-Type": "text/plain" }, body: text
    })).then(function (reply) {
        return { path: reply.path, graph: readGraphFile(JSON.stringify(reply.graph)) };
    });
}

// Asks the server to translate the provided instance named `name` exactly, found under solution/TSP-instances/.
// Resolves as requestTranslation does; rejects with "no instance of that name" when there is none.
function requestInstanceTranslation(name) {
    return serverAnswer(fetch("/translate-instance?name=" + encodeURIComponent(name), { method: "POST" })).then(function (reply) {
        return { path: reply.path, graph: readGraphFile(JSON.stringify(reply.graph)) };
    });
}

// Sends the tour `text`, chosen from the local disk as `fileName`, to /copy-tour, so it can be suggested again.
// Resolves to {path}, the copy's path in the project; rejects with the server's reason.
function requestTourCopy(text, fileName) {
    return serverAnswer(fetch("/copy-tour?name=" + encodeURIComponent(fileName), {
        method: "POST", headers: { "Content-Type": "text/plain" }, body: text
    }));
}

// The files the server suggests for `kind`, "graphs" or "tours", in its order: [{name, path, created, modified, accessed}].
function requestSuggestions(kind) {
    return fetch("/list/" + kind).then(function (response) { return response.json(); });
}

// The text of the file a suggestion names, by its `path` on the server; rejects when the server no longer has it.
function requestListedFile(path) {
    return fetch(path).then(function (response) {
        if (!response.ok) {
            throw new Error("the server no longer has it");
        }
        return response.text();
    });
}

// The solver's methods for `cityCount` cities, as its own TSPmethods describes them, and the folder the server
// offers for a tour of `instance`, the graph's .tsp or name: {cityCount, methods, outputFolder}; rejects with the reason.
function requestMethods(cityCount, instance) {
    return serverAnswer(fetch("/methods?cities=" + cityCount + "&instance=" + encodeURIComponent(instance)));
}

// Has the server run the solver on `instance`, the graph's .tsp or name, with `method`, the tour written to `output`,
// a folder inside out/ or a .tour file there. Resolves to {printed, path, text}: the solver's line, the tour's path
// in the project and its text; rejects with the reason in plain words, the solver's own when it refused.
function requestSolve(instance, method, output) {
    return serverAnswer(fetch("/solve?instance=" + encodeURIComponent(instance) + "&method=" + encodeURIComponent(method)
        + "&output=" + encodeURIComponent(output), { method: "POST" }));
}
