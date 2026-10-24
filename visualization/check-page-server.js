// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Checks solver-bridge/serve-page.js on a free port: what it serves, what it translates, and every request it must refuse.
// Run with Node from anywhere: node visualization/check-page-server.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const http = require("http");
const net = require("net");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");

const host = "127.0.0.1";
const projectRoot = path.resolve(__dirname, "..");
const sampleInstance = path.join(projectRoot, "solution", "TSP-instances", "coord", "burma14.tsp");
const sampleName = "server-check-burma14.tsp"; // removed from graphs/ when the check ends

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

// The checks, each [description, request, test on the answer]. Own and foreign stand for this server and another one.
function checks(port) {
    const own = "http://" + host + ":" + port;
    const foreign = "http://" + host + ":" + (port + 1);
    const instance = fileSystem.readFileSync(sampleInstance);
    const translated = (answer) => {
        const reply = JSON.parse(answer.body);
        return answer.status === 200 && reply.path === "visualization/graphs/" + sampleName.replace(".tsp", ".json")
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
        ["GET with a foreign Host, as a rebound name would send: 403", ["GET", "/", { Host: "elsewhere.invalid:" + port }], (a) => a.status === 403]
    ];
}

(async () => {
    if (!fileSystem.existsSync(translation.graphWriter)) {
        console.log("build/TSPgraph is missing: run bash build-TSPsolver.sh from the project root first.");
        process.exit(2);
    }
    const port = await findFreePort();
    const server = childProcess.spawn(process.execPath, [path.join(__dirname, "solver-bridge", "serve-page.js"), "--port", String(port)]);
    await new Promise((resolve) => server.stdout.once("data", resolve));
    let passed = 0;
    const all = checks(port);
    for (const [description, request, test] of all) {
        const [method, requestPath, headers, body] = request;
        const answer = await send(port, method, requestPath, Object.assign({ Host: host + ":" + port }, headers), body);
        const ok = test(answer);
        passed += ok ? 1 : 0;
        console.log((ok ? "  pass  " : "  FAIL  ") + description + " (" + answer.status + ")");
    }
    server.kill();
    for (const leftover of [sampleName, sampleName.replace(".tsp", ".json")]) {
        fileSystem.rmSync(path.join(translation.graphsFolder, leftover), { force: true });
    }
    console.log("\npage server on port " + port + ": " + passed + " of " + all.length + " checks pass.");
    process.exit(passed === all.length ? 0 : 1);
})();
