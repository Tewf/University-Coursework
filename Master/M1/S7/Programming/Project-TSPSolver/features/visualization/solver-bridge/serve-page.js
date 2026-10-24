// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Serves the page on 127.0.0.1, its files and the files its suggestions name; what the page posts, posted-files.js receives;
// the solver's methods and the solves, solver-runs.js runs.
// Run with Node from anywhere: node features/visualization/solver-bridge/serve-page.js [--port N] [--solve-time-limit S].
// Node's own modules only, no package.

const fileSystem = require("fs");
const http = require("http");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const momentaryFiles = require("./momentary-files.js");
const fileListing = require("./file-listing.js");
const postedFiles = require("./posted-files.js");
const solverRuns = require("./solver-runs.js");
const pageVersion = require("./page-version.js");
const pageScripts = require("../page-scripts.js");

const host = "127.0.0.1"; // this machine only: never every interface
const settings = pageScripts.loadPageScripts(["viewer-settings.js"]).viewerSettings.server;
const portArgument = process.argv.indexOf("--port");
const port = portArgument > 0 ? Number(process.argv[portArgument + 1]) : settings.port;
const limitArgument = process.argv.indexOf("--solve-time-limit");
const solveTimeLimit = limitArgument > 0 ? Number(process.argv[limitArgument + 1]) : settings.solveTimeLimitSeconds;
// The served folder as the file system names it, links resolved, so a path is compared with what it really is.
const servedFolder = fileSystem.realpathSync(pageScripts.visualizationFolder);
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

// Serves a page file under the page's folder: anything outside it, hidden, a folder, or missing is 404,
// whatever ".." or encoding the path holds. graphs/ and tours/ are not served from here, but by fileListing.
function servePageFile(response, decoded) {
    try {
        const file = fileSystem.realpathSync(path.resolve(servedFolder, decoded === "/" ? "index.html" : decoded.slice(1)));
        const relative = path.relative(servedFolder, file);
        const servable = file.startsWith(servedFolder + path.sep) && !relative.split(path.sep).some((part) => part.startsWith("."))
            && !relative.startsWith("graphs" + path.sep) && !relative.startsWith("tours" + path.sep) && fileSystem.statSync(file).isFile();
        serveChecked(response, servable ? file : null);
    } catch (error) {
        serveChecked(response, null);
    }
}

// The version of the page's code this server started with: the page compares it with the files' own, GET /version.
const startedWith = pageVersion.pageFilesHash();

// Every GET: the two listings the suggestions read, a listed file, or a page file.
//   /list/graphs: JSON [{name, path, created, modified, accessed}], the most recently created first
//   /list/tours: the same, the most recently opened first, then the most recently written
//   /files/<path in the project>: read-only, only what the listings could name; a tour served counts as opened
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
    if (decoded.startsWith("/files/")) {
        const projectPath = decoded.slice("/files/".length);
        const file = fileListing.listedFile(projectPath);
        if (file !== null && file.endsWith(".tour")) {
            fileListing.recordAccess(projectPath);
        }
        return serveChecked(response, file);
    }
    servePageFile(response, decoded);
}

const server = http.createServer((request, response) => {
    const [pathname, query] = request.url.split("?");
    if (!comesFromThisPage(request)) {
        request.resume();
        return answer(response, 403, "text/plain; charset=utf-8", "refused: not from this server's own page");
    }
    const name = new URLSearchParams(query || "").get("name") || "";
    const reply = (status, object) => answer(response, status, "application/json; charset=utf-8", JSON.stringify(object));
    if (request.method === "POST" && pathname === "/solve") {
        request.resume();
        try {
            return solverRuns.solve(new URLSearchParams(query || ""), solveTimeLimit, (result) => reply(result.status, result.reply));
        } catch (error) {
            return reply(500, { error: "the solve could not start: " + String(error.stderr || error.message).trim() });
        }
    }
    if (request.method === "POST" && postedFiles.receivePost(request, pathname, name, session, settings.largestTranslationBytes, reply)) {
        return;
    }
    // The version this server started with, and the page files' now: they differ once the files are newer than the server.
    if (request.method === "GET" && pathname === "/version") {
        return reply(200, { startedWith: startedWith, onDisk: pageVersion.pageFilesHash() });
    }
    if (request.method === "GET" && pathname === "/methods") {
        try {
            const result = solverRuns.methodsAnswer(new URLSearchParams(query || ""));
            return reply(result.status, result.reply);
        } catch (error) {
            return reply(500, { error: "TSPmethods failed: " + String(error.stderr || error.message).trim() });
        }
    }
    if (request.method === "GET") {
        return serveGet(response, pathname);
    }
    request.resume();
    answer(response, 405, "text/plain; charset=utf-8", "only GET, and POST to /translate, /translate-instance, /copy-tour or /solve");
});

if (!fileSystem.existsSync(translation.graphWriter)) {
    console.log("build/TSPgraph is missing: run bash build-TSPsolver.sh from the project root first.");
    process.exit(2);
}
const session = momentaryFiles.startSession();
server.on("error", (error) => {
    console.log("cannot listen on " + host + ":" + port + ": " + error.code + "; change server.port in viewer-settings.js");
    process.exit(1);
});
server.listen(port, host, () => {
    console.log("Serving " + translation.pageFolderInProject + "/ at http://" + host + ":" + port + "/ ; open it in a browser. Ctrl+C stops.");
});
