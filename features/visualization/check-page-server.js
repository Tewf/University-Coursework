// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-02. DALIA D4, an extra beyond the subject, see the report.
// Checks solver-bridge/serve-page.js on a free port: what it serves, translates, lists of the solver's methods and solves,
// every request it must refuse, and that its graph files go when it ends.
// Run with Node from anywhere: node features/visualization/check-page-server.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const http = require("http");
const net = require("net");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");
const momentaryFiles = require("./solver-bridge/momentary-files.js");
const pageScripts = require("./page-scripts.js");

const host = "127.0.0.1";
const projectRoot = translation.projectRoot;
// How the server names the page's files: by their path in the project, "features/visualization/graphs/...".
const page = translation.pageFolderInProject;
const sampleInstance = path.join(projectRoot, "solution", "TSP-instances", "coord", "burma14.tsp");
const sampleName = "server-check-burma14.tsp"; // translated by the server, and removed by it when it ends
const serverScript = path.join(__dirname, "solver-bridge", "serve-page.js");
// A tour, and a file that is not one, put under out/tours/ for the listing checks, removed at the end.
const sampleToursFolder = path.join(projectRoot, "out", "tours", "server-check");
const sampleTour = "NAME : sample\nTYPE : TOUR\nDIMENSION : 3\nTOUR_SECTION\n1\n2\n3\n-1\nEOF\n";

// A port nobody listens on now: the system picks one, and it is let go at once.
function findFreePort() {
    return new Promise((resolve) => {
        const probe = net.createServer().listen(0, host, () => {
            const port = probe.address().port;
            probe.close(() => resolve(port));
        });
    });
}

// Sends one request; resolves to {status, type, body}. `headers` replace the defaults, Host included.
function send(port, method, requestPath, headers, body) {
    return new Promise((resolve, reject) => {
        const request = http.request({ host: host, port: port, method: method, path: requestPath, headers: headers }, (response) => {
            const chunks = [];
            response.on("data", (chunk) => chunks.push(chunk));
            response.on("end", () => resolve({ status: response.statusCode, type: response.headers["content-type"],
                body: Buffer.concat(chunks).toString("utf8") }));
        });
        request.on("error", reject);
        request.end(body);
    });
}

// The solver's own table of methods for `cityCount` cities, as build/TSPmethods prints it.
function methodsTable(cityCount) {
    return JSON.parse(childProcess.execFileSync(path.join(projectRoot, "build", "TSPmethods"), [String(cityCount)], { encoding: "utf8" }));
}

// The checks, each [description, request, test on the answer]. Own and foreign stand for this server and another one.
function checks(port, serverProcessNumber) {
    const own = "http://" + host + ":" + port;
    const foreign = "http://" + host + ":" + (port + 1);
    const instance = fileSystem.readFileSync(sampleInstance);
    const translated = (answer) => {
        const reply = JSON.parse(answer.body);
        return answer.status === 200 && reply.path === page + "/graphs/" + sampleName.replace(".tsp", ".json")
            && reply.graph.translatedFrom === sampleName && fileSystem.existsSync(path.join(projectRoot, reply.path));
    };
    return [
        ["GET / serves the page as HTML", ["GET", "/", {}], (a) => a.status === 200 && a.type.startsWith("text/html") && a.body.includes("<title>TSP tour viewer")],
        ["GET a script serves it as JavaScript", ["GET", "/reading/tour-reader.js", {}], (a) => a.status === 200 && a.type.startsWith("text/javascript")],
        ["GET /../build-TSPsolver.sh is 404", ["GET", "/../build-TSPsolver.sh", {}], (a) => a.status === 404],
        ["GET /%2e%2e/%2e%2e/README.md is 404", ["GET", "/%2e%2e/%2e%2e/README.md", {}], (a) => a.status === 404],
        ["GET a missing file is 404", ["GET", "/no-such-file.js", {}], (a) => a.status === 404],
        ["POST a .tsp from the page: written, path returned, translatedFrom set", ["POST", "/translate?name=" + sampleName,
            { Origin: own, Referer: own + "/" }, instance], translated],
        ["POST a .tsp with neither Origin nor Referer, as curl does: translated", ["POST", "/translate?name=" + sampleName, {}, instance], translated],
        ["POST a name with a space: not supported format", ["POST", "/translate?name=bad%20name.tsp", {}, instance],
            (a) => a.status === 400 && JSON.parse(a.body).error === "not supported format"],
        ["POST a .txt: not supported format", ["POST", "/translate?name=notes.txt", {}, "a note"], (a) => a.status === 400],
        ["POST a broken .tsp: TSPgraph's reason, no full path", ["POST", "/translate?name=" + sampleName, {}, "NAME: broken\n"],
            (a) => a.status === 422 && !a.body.includes(projectRoot)],
        ["POST over the size limit: 413", ["POST", "/translate?name=" + sampleName, {}, Buffer.alloc(21 * 1024 * 1024, 32)], (a) => a.status === 413],
        ["POST with a foreign Origin: 403", ["POST", "/translate?name=" + sampleName, { Origin: foreign }, instance], (a) => a.status === 403],
        ["POST with Origin null, a page opened from a file: 403", ["POST", "/translate?name=" + sampleName, { Origin: "null" }, instance], (a) => a.status === 403],
        ["GET with a foreign Referer: 403", ["GET", "/", { Referer: foreign + "/" }], (a) => a.status === 403],
        ["GET with a foreign Host, as a rebound name would send: 403", ["GET", "/", { Host: "elsewhere.invalid:" + port }], (a) => a.status === 403],
        ["POST the .tsp again, after the broken one", ["POST", "/translate?name=" + sampleName, {}, instance], translated],
        ["POST a second .tsp: /list/graphs gives it first, by path, the most recently created first",
            ["POST", "/translate?name=server-check-second.tsp", {}, instance], (a) => a.status === 200],
        ["  ...", ["GET", "/list/graphs", {}], (a) => a.status === 200 && JSON.parse(a.body)[0].name === page + "/graphs/server-check-second.json"
            && JSON.parse(a.body)[1].name === page + "/graphs/" + sampleName.replace(".tsp", ".json")],
        ["GET a listed graph by its path serves it", ["GET", "/files/" + page + "/graphs/" + sampleName.replace(".tsp", ".json"), {}],
            (a) => a.status === 200 && JSON.parse(a.body).translatedFrom === sampleName],
        ["POST /copy-tour keeps a local tour in features/visualization/tours/", ["POST", "/copy-tour?name=server-check-copied.tour", {}, sampleTour],
            (a) => a.status === 200 && JSON.parse(a.body).path === page + "/tours/server-check-copied.tour"
            && fileSystem.existsSync(path.join(projectRoot, page, "tours", "server-check-copied.tour"))],
        ["GET /list/tours: the copied tour first, opened last; the out/tours/ tour listed; the .txt not",
            ["GET", "/list/tours", {}], (a) => a.status === 200 && JSON.parse(a.body)[0].name === page + "/tours/server-check-copied.tour"
            && JSON.parse(a.body).some((entry) => entry.name === "out/tours/server-check/sample.tour")
            && !JSON.parse(a.body).some((entry) => entry.name.endsWith(".txt"))],
        ["GET the out/tours/ tour serves it, and counts as opened", ["GET", "/files/out/tours/server-check/sample.tour", {}],
            (a) => a.status === 200 && a.body.includes("TOUR_SECTION")],
        ["  ... /list/tours now gives it first: the most recently opened first", ["GET", "/list/tours", {}],
            (a) => JSON.parse(a.body)[0].name === "out/tours/server-check/sample.tour"],
        ["POST /copy-tour named ../escape.tour: not supported format", ["POST", "/copy-tour?name=..%2Fescape.tour", {}, sampleTour],
            (a) => a.status === 400 && !fileSystem.existsSync(path.join(projectRoot, page, "escape.tour"))],
        ["POST /copy-tour of a .txt: not supported format", ["POST", "/copy-tour?name=notes.txt", {}, "a note"], (a) => a.status === 400],
        ["GET a .txt under out/tours/ is 404", ["GET", "/files/out/tours/server-check/notes.txt", {}], (a) => a.status === 404],
        ["GET /files/out/tours/../../build-TSPsolver.sh is 404", ["GET", "/files/out/tours/../../build-TSPsolver.sh", {}], (a) => a.status === 404],
        ["GET /files/out/tours/%2e%2e/%2e%2e/build-TSPsolver.sh is 404", ["GET", "/files/out/tours/%2e%2e/%2e%2e/build-TSPsolver.sh", {}], (a) => a.status === 404],
        ["GET /files/features/visualization/viewer-settings.js is 404: not a listed folder", ["GET", "/files/" + page + "/viewer-settings.js", {}], (a) => a.status === 404],
        ["GET /files/features/visualization/graphs/README.md is 404: graphs/ serves .json only", ["GET", "/files/" + page + "/graphs/README.md", {}], (a) => a.status === 404],
        ["GET the server's hidden session record is 404", ["GET", "/files/" + page + "/graphs/.serve-page-session-" + serverProcessNumber + ".json", {}],
            (a) => a.status === 404],
        ["POST /translate-instance?name=dantzig42: the provided instance found by name and translated", ["POST", "/translate-instance?name=dantzig42", {}, ""],
            (a) => a.status === 200 && JSON.parse(a.body).path === page + "/graphs/dantzig42.json" && JSON.parse(a.body).graph.translatedFrom === "dantzig42.tsp"],
        ["POST /translate-instance?name=dantzig42-trivial: a tour's name with its method finds its instance", ["POST", "/translate-instance?name=dantzig42-trivial", {}, ""],
            (a) => a.status === 200 && JSON.parse(a.body).path === page + "/graphs/dantzig42.json" && JSON.parse(a.body).graph.translatedFrom === "dantzig42.tsp"],
        ["POST /translate-instance of a name no instance has: 404, said", ["POST", "/translate-instance?name=no-such-instance", {}, ""],
            (a) => a.status === 404 && JSON.parse(a.body).error === "no instance of that name"],
        ["POST /translate-instance named ../burma14: not supported format", ["POST", "/translate-instance?name=..%2Fburma14", {}, ""], (a) => a.status === 400],
        ["POST /translate-instance named coord/burma14: only an exact name, not a path", ["POST", "/translate-instance?name=coord%2Fburma14", {}, ""], (a) => a.status === 400],
        ["GET /list/tours from a foreign page: 403", ["GET", "/list/tours", { Referer: foreign + "/" }], (a) => a.status === 403],
        ["GET /methods?cities=52 for berlin52: TSPmethods' own list, each with its time, a method too large with the largest size it fits, the folder out/tours/coord/",
            ["GET", "/methods?cities=52&instance=berlin52", {}], (a) => {
                const reply = JSON.parse(a.body);
                const own = methodsTable(52).methods.map((method) => method.name);
                return a.status === 200 && JSON.stringify(reply.methods.map((method) => method.name)) === JSON.stringify(own)
                    && reply.methods.every((method) => typeof method.seconds === "number" && method.seconds >= 0)
                    && reply.methods.filter((method) => !method.fits).every((method) => method.fitsUpTo < 52
                        && methodsTable(method.fitsUpTo).methods.find((same) => same.name === method.name).fits
                        && !methodsTable(method.fitsUpTo + 1).methods.find((same) => same.name === method.name).fits)
                    && reply.outputFolder === "out/tours/coord/";
            }],
        ["GET /methods for an instance the server cannot find: the methods, and no folder", ["GET", "/methods?cities=24&instance=nowhere", {}],
            (a) => a.status === 200 && JSON.parse(a.body).outputFolder === null],
        ["GET /methods?cities=0: refused", ["GET", "/methods?cities=0", {}], (a) => a.status === 400],
        ...solveChecks()
    ];
}

// The solves from the page, POST /solve, each [description, request, test]: into out/ by folder and by file, kept as
// asked; refused for a method the solver does not list, an output outside out/ or climbing out of it, the solver's
// own refusal said. The tours go to sampleToursFolder, removed at the end.
function solveChecks() {
    const solve = (instance, method, output) => ["POST", "/solve?instance=" + instance + "&method=" + method + "&output=" + encodeURIComponent(output), {}, ""];
    const folder = "out/tours/server-check/";
    const written = (expected) => (a) => {
        const reply = JSON.parse(a.body);
        return a.status === 200 && reply.path === expected && fileSystem.existsSync(path.join(projectRoot, expected))
            && reply.text.includes("DIMENSION : 52") && reply.printed.includes("tour length") && !reply.printed.includes(projectRoot);
    };
    return [
        ["POST /solve berlin52 with trivial into a folder: TSPsolver names it berlin52-trivial.tour", solve("berlin52", "trivial", folder),
            written(folder + "berlin52-trivial.tour")],
        ["POST /solve berlin52 with trivial into a file: the path kept as asked", solve("berlin52.tsp", "trivial", folder + "by-hand.tour"),
            written(folder + "by-hand.tour")],
        ["POST /solve with a method the solver does not list: refused", solve("berlin52", "no-such-method", folder), (a) => a.status === 400],
        ["POST /solve into a file outside out/: refused, nothing written", solve("berlin52", "trivial", page + "/tours/solved.tour"),
            (a) => a.status === 400 && !fileSystem.existsSync(path.join(projectRoot, page, "tours", "solved.tour"))],
        ["POST /solve climbing out of out/ with ..: refused, nothing written", solve("berlin52", "trivial", "out/../escaped.tour"),
            (a) => a.status === 400 && !fileSystem.existsSync(path.join(projectRoot, "escaped.tour"))],
        ["POST /solve berlin52 with held-karp: the solver's own refusal, said", solve("berlin52", "held-karp", folder),
            (a) => a.status === 422 && JSON.parse(a.body).error.includes("this machine's memory allows")],
        ["POST /solve gr17 with held-karp: solved", solve("gr17", "held-karp", folder), (a) => a.status === 200],
        ["POST /solve for an instance nowhere: 404", solve("nowhere", "trivial", folder), (a) => a.status === 404]
    ];
}

// The page against a server older than it, through the page's own code, reading/server-requests.js, its fetch()
// sent to the server on `port`. Returns [passed, description] pairs:
//   GET /version at start: the version the server started with is its files' own
//   a page file added after the start: the server says its files have changed, and the page names it older, once
//     for the handshake and again for the methods it then asks for
//   a request the server does not know, as an older server answers /methods: 404 in text, said in words, no parser's message
async function versionChecks(port) {
    const results = [];
    const page = pageScripts.loadPageScripts(["reading/graph-file-reader.js", "reading/server-requests.js"]);
    page.fetch = (requestPath, options) => fetch("http://" + host + ":" + port + requestPath, options);
    const version = await page.fetch("/version").then((response) => response.json());
    results.push([version.startedWith === version.onDisk, "GET /version at start: the server runs the page's own files (" + version.startedWith + ")"]);
    const newer = path.join(__dirname, "server-check-newer.js");
    fileSystem.writeFileSync(newer, "// A page file the server did not start with.\n");
    try {
        const changed = await page.fetch("/version").then((response) => response.json());
        const named = await page.serverRunsThisPage().then(() => "", (error) => error.message);
        const methods = await page.requestMethods(52, "berlin52").then(() => "", (error) => error.message);
        results.push([changed.startedWith !== changed.onDisk && named === page.olderServerSentence && methods === page.olderServerSentence,
            "a page file newer than the server: detected, and named: \"" + named + "\""]);
    } finally {
        fileSystem.rmSync(newer, { force: true });
    }
    const unknown = await page.fetch("/no-such-request");
    const said = page.serverProblem(unknown.status, unknown.headers.get("Content-Type")) || "";
    results.push([unknown.status === 404 && said.includes("older than this page") && !/JSON|token/.test(said),
        "a request the server does not know, 404 in text: said in words, \"" + said.slice(0, 50) + "...\""]);
    return results;
}

// A server whose time limit for a solve is a millisecond: pr1002 solved there is stopped, the solver killed, and said.
async function timeLimitCheck(port) {
    const server = await startServer(port, ["--solve-time-limit", "0.001"]);
    const answer = await send(port, "POST", "/solve?instance=pr1002&method=trivial&output=out%2Ftours%2Fserver-check%2F", { Host: host + ":" + port }, "");
    await stopServer(server, "SIGTERM");
    return [answer.status === 504 && JSON.parse(answer.body).error.includes("time limit"), "POST /solve past the time limit: stopped, killed, said (" + answer.status + ")"];
}

// Polls `condition` every 50 ms, up to 10 s; resolves to its last answer.
async function until(condition) {
    for (let i = 0; i < 200 && !condition(); i++) {
        await new Promise((resolve) => setTimeout(resolve, 50));
    }
    return condition();
}

// Starts serve-page.js on `port`, with `extra` arguments; resolves once it serves, with {process, output}, output.text all it printed.
async function startServer(port, extra) {
    const server = { process: childProcess.spawn(process.execPath, [serverScript, "--port", String(port)].concat(extra || [])), output: { text: "" } };
    server.process.stdout.on("data", (chunk) => { server.output.text += chunk; });
    await until(() => server.output.text.includes("Serving " + page + "/"));
    return server;
}

// Ends `server` with `signal`, and resolves once it has ended.
function stopServer(server, signal) {
    return new Promise((resolve) => {
        server.process.once("exit", resolve);
        server.process.kill(signal);
    });
}

// The graph files are momentary: what a session writes goes when it ends, by Ctrl+C or by the next
// session after a kill, and a file put in graphs/ by hand is never touched. Returns [passed, description] pairs.
async function cleanupChecks(port) {
    const inGraphs = (name) => fileSystem.existsSync(path.join(translation.graphsFolder, name));
    const post = (name) => send(port, "POST", "/translate?name=" + name, { Host: host + ":" + port }, fileSystem.readFileSync(sampleInstance));
    const byHand = path.join(translation.graphsFolder, "server-check-by-hand.json");
    fileSystem.writeFileSync(byHand, "{\"put\": \"by hand\"}");
    // A pair translated by the translator alone, and a tour copy, both marked, left as by an older server.
    const translateAlone = (name) => {
        fileSystem.copyFileSync(sampleInstance, path.join(translation.graphsFolder, name + ".tsp"));
        translation.translateInstance(path.join(translation.graphsFolder, name + ".tsp"), path.join(translation.graphsFolder, name + ".json"));
    };
    translateAlone("server-check-stale");
    const staleCopy = path.join(projectRoot, page, "tours", "server-check-stale.tour");
    fileSystem.writeFileSync(staleCopy, momentaryFiles.tourCopyMark + "\n" + sampleTour);
    const results = [];
    let server = await startServer(port);
    results.push([!inGraphs("server-check-stale.tsp") && !inGraphs("server-check-stale.json") && !fileSystem.existsSync(staleCopy)
        && server.output.text.includes("Removed at start") && fileSystem.existsSync(byHand),
        "started: the stale marked pair and tour copy removed, and said; the hand file kept"]);
    translateAlone("server-check-marked");
    const overwrite = await post("server-check-marked.tsp");
    results.push([overwrite.status === 200, "POST a .tsp whose marked pair is there: overwritten, not 409 (" + overwrite.status + ")"]);
    translateAlone("server-check-alone");
    const interrupted = (await post("server-check-interrupted.tsp")).status === 200 && inGraphs("server-check-interrupted.json");
    const clash = await post("server-check-by-hand.tsp");
    results.push([clash.status === 409 && fileSystem.readFileSync(byHand, "utf8") === "{\"put\": \"by hand\"}",
        "POST a .tsp whose .json was put there by hand: 409, the hand file untouched"]);
    await stopServer(server, "SIGINT");
    results.push([interrupted && !inGraphs("server-check-interrupted.tsp") && !inGraphs("server-check-interrupted.json")
        && server.output.text.includes("graphs/server-check-interrupted.tsp, graphs/server-check-interrupted.json"),
        "Ctrl+C (SIGINT): the session's .tsp and .json removed, and said"]);
    results.push([!inGraphs("server-check-alone.tsp") && !inGraphs("server-check-alone.json") && !inGraphs("server-check-marked.json"),
        "Ctrl+C: a marked pair the translator wrote alone during the session removed too"]);
    server = await startServer(port);
    await post("server-check-killed.tsp");
    await stopServer(server, "SIGKILL");
    const leftBehind = inGraphs("server-check-killed.tsp") && inGraphs("server-check-killed.json");
    server = await startServer(port);
    results.push([leftBehind && !inGraphs("server-check-killed.tsp") && !inGraphs("server-check-killed.json")
        && server.output.text.includes("ended without cleaning"),
        "killed (SIGKILL), then started again: the leftovers removed at start, and said"]);
    await stopServer(server, "SIGTERM");
    results.push([fileSystem.existsSync(byHand), "the file put in graphs/ by hand survived all of it"]);
    fileSystem.rmSync(byHand);
    return results;
}

(async () => {
    if (!fileSystem.existsSync(translation.graphWriter)) {
        console.log("build/TSPgraph is missing: run bash build-TSPsolver.sh from the project root first.");
        process.exit(2);
    }
    const port = await findFreePort();
    fileSystem.mkdirSync(sampleToursFolder, { recursive: true });
    fileSystem.writeFileSync(path.join(sampleToursFolder, "sample.tour"), sampleTour);
    fileSystem.writeFileSync(path.join(sampleToursFolder, "notes.txt"), "not a tour");
    const server = await startServer(port);
    const results = [];
    for (const [description, request, test] of checks(port, server.process.pid)) {
        const [method, requestPath, headers, body] = request;
        const answer = await send(port, method, requestPath, Object.assign({ Host: host + ":" + port }, headers), body);
        results.push([test(answer), description + " (" + answer.status + ")"]);
    }
    results.push(...await versionChecks(port));
    await stopServer(server, "SIGTERM");
    results.push(await timeLimitCheck(port));
    fileSystem.rmSync(sampleToursFolder, { recursive: true, force: true });
    results.push([["graphs/" + sampleName, "graphs/" + sampleName.replace(".tsp", ".json"), "graphs/server-check-second.json", "tours/server-check-copied.tour",
        "graphs/dantzig42.tsp", "graphs/dantzig42.json"]
        .every((name) => !fileSystem.existsSync(path.join(projectRoot, page, name))),
        "SIGTERM: the graphs translated and the tour copied above are gone"]);
    results.push(...await cleanupChecks(port));
    results.forEach((result) => console.log((result[0] ? "  pass  " : "  FAIL  ") + result[1]));
    const passed = results.filter((result) => result[0]).length;
    console.log("\npage server on port " + port + ": " + passed + " of " + results.length + " checks pass.");
    process.exit(passed === results.length ? 0 : 1);
})();
