// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Asks the page's own server, solver-bridge/serve-page.js, to translate a picked .tsp through TSPgraph.
// Needs graph-file-reader.js loaded first. The only fetch() of the page, to its own origin.

// True when the page came from its own server, which can translate; false when it was opened from the file.
function pageIsServed() {
    return window.location.protocol === "http:";
}

// Sends the .tsp `text`, named `fileName`, to /translate on this page's own origin.
// Resolves to {path, graph}: the graph file's path in the project, and the graph read as a picked
// graph file is; rejects with the server's reason.
function requestTranslation(text, fileName) {
    return fetch("/translate?name=" + encodeURIComponent(fileName), {
        method: "POST",
        headers: { "Content-Type": "text/plain" },
        body: text
    }).then(function (response) {
        return response.json().then(function (reply) {
            if (!response.ok) {
                throw new Error(reply.error);
            }
            return { path: reply.path, graph: readGraphFile(JSON.stringify(reply.graph)) };
        });
    });
}
