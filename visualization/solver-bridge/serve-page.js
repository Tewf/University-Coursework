// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Serves the page on 127.0.0.1, and translates a .tsp the page sends through TSPgraph, so a picked .tsp opens by itself.
// Run with Node from anywhere: node visualization/solver-bridge/serve-page.js [--port N]. Node's own modules only, no package.

const fileSystem = require("fs");
const http = require("http");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const sessionFiles = require("./session-files.js");
const fileListing = require("./file-listing.js");
const pageScripts = require("../page-scripts.js");

const host = "127.0.0.1"; // this machine only: never every interface
const settings = pageScripts.loadPageScripts(["viewer-settings.js"]).viewerSettings.server;
const portArgument = process.argv.indexOf("--port");
const port = portArgument > 0 ? Number(process.argv[portArgument + 1]) : settings.port;
// The served folder as the file system names it, links resolved, so a path is compared with what it really is.
const servedFolder = fileSystem.realpathSync(pageScripts.visualizationFolder);
const projectRoot = path.resolve(pageScripts.visualizationFolder, "..");
const contentTypes = {
    ".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8", ".md": "text/markdown; charset=utf-8", ".svg": "image/svg+xml",
    ".png": "image/png", ".tsp": "text/plain; charset=utf-8", ".tour": "text/plain; charset=utf-8"
};

// Whether `request` comes from this server's own page, or says nothing of where it comes from.
// A server on 127.0.0.1 with no login still receives requests from any web page open in the browser,
// which could make the browser post to it; and a name that resolves to 127.0.0.1 could pose as it.
// So the Host must be this server, and an Origin or a Referer, when present, must be this server too.
// curl and scripts send neither Origin nor Referer, and are let through.
function comesFromThisPage(request) {
    const ownHosts = [host + ":" + port, "localhost:" + port];
    const ownOrigins = ownHosts.map((ownHost) => "http://" + ownHost);
    const origin = request.headers.origin;
    const referer = request.headers.referer;
    return ownHosts.includes(request.headers.host)
        && (origin === undefined || ownOrigins.includes(origin))
        && (referer === undefined || ownOrigins.some((ownOrigin) => referer.startsWith(ownOrigin + "/")));
}

// Writes `body` with `status` and its content type, and ends the answer.
function answer(response, status, contentType, body) {
    response.writeHead(status, { "Content-Type": contentType, "X-Content-Type-Options": "nosniff" });
    response.end(body);
}

// Serves `file`, a real file already checked, with its content type; null is 404.
function serveChecked(response, file) {
    if (file === null) {
        return answer(response, 404, "text/plain; charset=utf-8", "not found");
    }
    answer(response, 200, contentTypes[path.extname(file)] || "application/octet-stream", fileSystem.readFileSync(file));
}

// Serves a page file under visualization/: anything outside it, hidden, a folder, or missing is 404,
// whatever ".." or encoding the path holds. graphs/ is not served from here, but by fileListing.
function servePageFile(response, decoded) {
    try {
        const file = fileSystem.realpathSync(path.resolve(servedFolder, decoded === "/" ? "index.html" : decoded.slice(1)));
        const relative = path.relative(servedFolder, file);
        const servable = file.startsWith(servedFolder + path.sep) && !relative.split(path.sep).some((part) => part.startsWith("."))
            && !relative.startsWith("graphs" + path.sep) && fileSystem.statSync(file).isFile();
        serveChecked(response, servable ? file : null);
    } catch (error) {
        serveChecked(response, null);
    }
}

// Every GET: the two listings the suggestions read, a listed graph or tour, or a page file.
//   /list/graphs, /list/tours: JSON [{name, path, modified}], newest first
//   /graphs/<name>.json and /tours/<path>.tour: read-only, only what the listings could name
function serveGet(response, pathname) {
    let decoded;
    try {
        decoded = decodeURIComponent(pathname);
    } catch (error) {
        return serveChecked(response, null);
    }
    const json = "application/json; charset=utf-8";
    if (decoded === "/list/graphs") {
        return answer(response, 200, json, JSON.stringify(fileListing.listGraphs()));
    }
    if (decoded === "/list/tours") {
        return answer(response, 200, json, JSON.stringify(fileListing.listTours()));
    }
    if (decoded.startsWith("/graphs/")) {
        return serveChecked(response, fileListing.graphFile(decoded.slice("/graphs/".length)));
    }
    if (decoded.startsWith("/tours/")) {
        return serveChecked(response, fileListing.tourFile(decoded.slice("/tours/".length)));
    }
    servePageFile(response, decoded);
}

// Translates the .tsp in the request's body, named by ?name=: writes it into graphs/, runs the one
// translation, and answers JSON {path, graph}, the path relative to the project, or {error}.
// Both files are this session's, removed when the server ends; a file of that name it did not write is left alone.
function translatePosted(request, response, name) {
    const json = "application/json; charset=utf-8";
    if (!/^[A-Za-z0-9._-]+\.tsp$/.test(name)) {
        request.resume();
        return answer(response, 400, json, JSON.stringify({ error: "not supported format" }));
    }
    // Past the limit, the rest of the body is read and dropped, so the answer still reaches the page.
    const chunks = [];
    let received = 0;
    request.on("data", (chunk) => {
        received += chunk.length;
        if (received <= settings.largestTranslationBytes) {
            chunks.push(chunk);
        }
    });
    request.on("end", () => {
        if (received > settings.largestTranslationBytes) {
            return answer(response, 413, json, JSON.stringify({ error: "the file is larger than the server accepts" }));
        }
        const graphName = name.replace(/\.tsp$/, ".json");
        const taken = [name, graphName].find((fileName) => !session.mayWrite(fileName));
        if (taken !== undefined) {
            return answer(response, 409, json, JSON.stringify({ error: "visualization/graphs/" + taken
                + " is already there and was not written by this server: it is left alone" }));
        }
        const instanceFile = path.join(translation.graphsFolder, name);
        const graphFile = path.join(translation.graphsFolder, graphName);
        try {
            session.recordWritten(name);
            session.recordWritten(graphName);
            fileSystem.writeFileSync(instanceFile, Buffer.concat(chunks));
            translation.translateInstance(instanceFile, graphFile);
            answer(response, 200, json, JSON.stringify({
                path: path.relative(projectRoot, graphFile).split(path.sep).join("/"),
                graph: JSON.parse(fileSystem.readFileSync(graphFile, "utf8"))
            }));
        } catch (error) {
            // TSPgraph names the file by its full path: only the part inside the project is said.
            const reason = String(error.stderr || error.message).trim().split(projectRoot + path.sep).join("");
            answer(response, 422, json, JSON.stringify({ error: reason }));
        }
    });
}

const server = http.createServer((request, response) => {
    const [pathname, query] = request.url.split("?");
    if (!comesFromThisPage(request)) {
        request.resume();
        return answer(response, 403, "text/plain; charset=utf-8", "refused: not from this server's own page");
    }
    if (request.method === "POST" && pathname === "/translate") {
        return translatePosted(request, response, new URLSearchParams(query || "").get("name") || "");
    }
    if (request.method === "GET") {
        return serveGet(response, pathname);
    }
    request.resume();
    answer(response, 405, "text/plain; charset=utf-8", "only GET, and POST /translate");
});

if (!fileSystem.existsSync(translation.graphWriter)) {
    console.log("build/TSPgraph is missing: run bash build-TSPsolver.sh from the project root first.");
    process.exit(2);
}
const session = sessionFiles.startSession();
server.on("error", (error) => {
    console.log("cannot listen on " + host + ":" + port + ": " + error.code + "; change server.port in viewer-settings.js");
    process.exit(1);
});
server.listen(port, host, () => {
    console.log("Serving visualization/ at http://" + host + ":" + port + "/ ; open it in a browser. Ctrl+C stops.");
});
