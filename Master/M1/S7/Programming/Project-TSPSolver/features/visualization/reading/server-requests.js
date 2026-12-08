// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The page's requests to its own server, solver-bridge/serve-page.js: the page's only fetch() calls, to its own origin.
// Needs graph-file-reader.js loaded first.

// True when the page came from its own server, which can translate, list and copy; false when it was opened from the file
// or is published on a static site.
function pageIsServed() {
    return window.location.protocol === "http:" && !pageIsStatic();
}

// True when the page is published on a static site, where there is no server and no reader to start one: over https,
// or with "?static" in its address, as the coursework site embeds it. The solver's methods are then left out, with no
// note about a server.
function pageIsStatic() {
    return window.location.protocol === "https:" || new URLSearchParams(window.location.search).has("static");
}

// What to do about a server older than the page: one sentence, said at the top and by every part that needs it.
var olderServerSentence = "the server is older than this page: stop it (Ctrl+C) and start it again with "
    + "node features/visualization/solver-bridge/serve-page.js";

// In plain words, why an answer of `status` with `contentType` is not the JSON the page asked for; null when it is.
// A server older than the page answers a request it does not know with 404 and text.
function serverProblem(status, contentType) {
    if (/^application\/json/.test(contentType || "")) {
        return null;
    }
    return status === 404 ? "the server does not know this request: " + olderServerSentence
        : "the server answered " + status + " without the data the page asked for";
}

// The server's JSON answer to `request`, a fetch() promise; rejects with the server's reason when it refuses, or with
// a sentence when the answer is not its JSON, never with a parser's message.
function serverAnswer(request) {
    return request.then(function (response) {
        var problem = serverProblem(response.status, response.headers.get("Content-Type"));
        if (problem !== null) {
            throw new Error(problem);
        }
        return response.json().then(function (reply) {
            if (!response.ok) {
                throw new Error(reply.error);
            }
            return reply;
        });
    });
}

// Whether the server runs this page's own code, asked once, GET /version: the version it started with against its
// files' now (solver-bridge/page-version.js). Resolves when they are the same; rejects with olderServerSentence when
// they differ, or when the server cannot even say, older than the handshake itself.
var serverVersionChecked = null;
function serverRunsThisPage() {
    if (serverVersionChecked === null) {
        serverVersionChecked = serverAnswer(fetch("/version")).then(function (version) {
            if (version.startedWith !== version.onDisk) {
                throw new Error(olderServerSentence);
            }
        }, function () {
            throw new Error(olderServerSentence);
        });
    }
    return serverVersionChecked;
}

// The answer to `send()`, a fetch() promise, once the server is known to run this page's code: every request goes so.
function askServer(send) {
    return serverRunsThisPage().then(function () { return serverAnswer(send()); });
}

// Sends the .tsp `text`, named `fileName`, to /translate. Resolves to {path, graph}: the graph file's path
// in the project, and the graph read as a chosen graph file is; rejects with the server's reason.
function requestTranslation(text, fileName) {
    return askServer(function () {
        return fetch("/translate?name=" + encodeURIComponent(fileName), { method: "POST", headers: { "Content-Type": "text/plain" }, body: text });
    }).then(function (reply) {
        return { path: reply.path, graph: readGraphFile(JSON.stringify(reply.graph)) };
    });
}

// Asks the server to translate the provided instance named `name` exactly, found under solution/TSP-instances/.
// Resolves as requestTranslation does; rejects with "no instance of that name" when there is none.
function requestInstanceTranslation(name) {
    return askServer(function () {
        return fetch("/translate-instance?name=" + encodeURIComponent(name), { method: "POST" });
    }).then(function (reply) {
        return { path: reply.path, graph: readGraphFile(JSON.stringify(reply.graph)) };
    });
}

// Sends the tour `text`, chosen from the local disk as `fileName`, to /copy-tour, so it can be suggested again.
// Resolves to {path}, the copy's path in the project; rejects with the server's reason.
function requestTourCopy(text, fileName) {
    return askServer(function () {
        return fetch("/copy-tour?name=" + encodeURIComponent(fileName), { method: "POST", headers: { "Content-Type": "text/plain" }, body: text });
    });
}

// The files the server suggests for `kind`, "graphs" or "tours", in its order: [{name, path, created, modified, accessed}].
function requestSuggestions(kind) {
    return askServer(function () { return fetch("/list/" + kind); });
}

// The text of the file a suggestion names, by its `path` on the server; rejects when the server no longer has it.
function requestListedFile(path) {
    return serverRunsThisPage().then(function () { return fetch(path); }).then(function (response) {
        if (!response.ok) {
            throw new Error("the server no longer has it");
        }
        return response.text();
    });
}

// The solver's methods for `cityCount` cities, as its own TSPmethods describes them, and the folder the server
// offers for a tour of `instance`, the graph's .tsp or name: {cityCount, methods, outputFolder}; rejects with the reason.
function requestMethods(cityCount, instance) {
    return askServer(function () { return fetch("/methods?cities=" + cityCount + "&instance=" + encodeURIComponent(instance)); });
}

// Has the server run the solver on `instance`, the graph's .tsp or name, with `method`, the tour written to `output`,
// a folder inside out/ or a .tour file there. Resolves to {printed, path, text}: the solver's line, the tour's path
// in the project and its text; rejects with the reason in plain words, the solver's own when it refused.
function requestSolve(instance, method, output) {
    return askServer(function () {
        return fetch("/solve?instance=" + encodeURIComponent(instance) + "&method=" + encodeURIComponent(method)
            + "&output=" + encodeURIComponent(output), { method: "POST" });
    });
}
