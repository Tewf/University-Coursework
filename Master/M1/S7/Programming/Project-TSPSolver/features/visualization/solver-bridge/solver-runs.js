// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Runs the solver's own programs for the page, directly, never through a shell: build/TSPmethods for the methods and
// their costs on an instance's size; build/TSPsolver for a tour of the instance a panel's graph came from, into out/.

const childProcess = require("child_process");
const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const fileListing = require("./file-listing.js");

const projectRoot = translation.projectRoot;
const methodsProgram = path.join(projectRoot, "build", "TSPmethods");
const solverProgram = path.join(projectRoot, "build", "TSPsolver");
const outFolder = path.join(projectRoot, "out");
const instancesFolder = path.join(projectRoot, "solution", "TSP-instances");
// TSPmethods answers at once; past this many ms it is stopped. PROVISIONAL.
const methodsTimeLimit = 10000;

// The solver's methods for `cityCount` cities, as build/TSPmethods prints them, its own table, never a list kept
// here: {cityCount, methods: [{name, idea, time, memory, steps, bytes, fits, written}]}. Throws its reason on failure.
function describeMethods(cityCount) {
    return JSON.parse(childProcess.execFileSync(methodsProgram, [String(cityCount)], { encoding: "utf8", timeout: methodsTimeLimit }));
}

// The largest number of cities each method fits this machine for, by its name, found once and kept for the run.
const largestFitting = new Map();

// The largest number of cities the method `name` fits this machine for, `refusedSize` being one it does not:
// TSPmethods asked for the size halfway between one that fits and one that does not, until they meet, its "fits" read.
function largestFittingSize(name, refusedSize) {
    if (!largestFitting.has(name)) {
        let fitting = 1;
        let refused = refusedSize;
        while (refused - fitting > 1) {
            const middle = Math.floor((fitting + refused) / 2);
            const method = describeMethods(middle).methods.find((described) => described.name === name);
            if (method !== undefined && method.fits) {
                fitting = middle;
            } else {
                refused = middle;
            }
        }
        largestFitting.set(name, fitting);
    }
    return largestFitting.get(name);
}

// The .tsp of the instance `instance`, a panel's graph: the copy translated into graphs/ when `instance` names one,
// "berlin52.tsp", else the provided instance of its name under solution/TSP-instances/; null when neither is.
function instanceFile(instance) {
    if (!/^[A-Za-z0-9._-]+$/.test(instance)) {
        return null;
    }
    const copy = path.join(translation.graphsFolder, instance);
    if (instance.endsWith(".tsp") && fileSystem.existsSync(copy)) {
        return copy;
    }
    return fileListing.instanceNamed(instance.replace(/\.tsp$/, ""));
}

// The folder offered for the tours of the instance `file`: out/tours/ and its subfolder under solution/TSP-instances/,
// "out/tours/coord/", or "out/tours/other/" for an instance from anywhere else.
function outputFolderFor(file) {
    const relative = path.relative(instancesFolder, path.dirname(file));
    const inside = relative === "" || (!relative.startsWith("..") && !path.isAbsolute(relative));
    return "out/tours/" + (inside && relative !== "" ? relative.split(path.sep).join("/") : "other") + "/";
}

// The answer to GET /methods?cities=<n>&instance=<name>, {status, reply}: the methods for n cities as TSPmethods
// describes them, each one too large with `fitsUpTo`, the largest size it fits; and `outputFolder`, the folder to offer
// for a tour of the instance, null when its .tsp is nowhere the server can read.
function methodsAnswer(query) {
    const cityCount = Number(query.get("cities"));
    if (!Number.isInteger(cityCount) || cityCount < 1) {
        return { status: 400, reply: { error: "the number of cities must be a whole number, at least 1" } };
    }
    if (!fileSystem.existsSync(methodsProgram)) {
        return { status: 503, reply: { error: "build/TSPmethods is missing: run bash build-TSPsolver.sh from the project root" } };
    }
    const described = describeMethods(cityCount);
    described.methods.filter((method) => !method.fits).forEach((method) => {
        method.fitsUpTo = largestFittingSize(method.name, cityCount);
    });
    const file = instanceFile(query.get("instance") || "");
    described.outputFolder = file === null ? null : outputFolderFor(file);
    return { status: 200, reply: described };
}

// The full path `output` names, a path in the project, when it lies inside out/: a folder, ending with "/", or a .tour
// file; whatever ".." it holds, resolved first, and the links of its nearest existing folder followed. Null otherwise.
function checkedOutput(output) {
    if (!output.endsWith("/") && !output.endsWith(".tour")) {
        return null;
    }
    const resolved = path.resolve(projectRoot, output);
    if (!resolved.startsWith(outFolder + path.sep) && resolved !== outFolder) {
        return null;
    }
    fileSystem.mkdirSync(outFolder, { recursive: true });
    let existing = resolved;
    while (!fileSystem.existsSync(existing)) {
        existing = path.dirname(existing);
    }
    const realOut = fileSystem.realpathSync(outFolder);
    const real = fileSystem.realpathSync(existing);
    if (real !== realOut && !real.startsWith(realOut + path.sep)) {
        return null;
    }
    return output.endsWith("/") ? resolved + path.sep : resolved;
}

// `text` with every full path inside the project cut to its part in the project, "out/tours/...".
function inProject(text) {
    return text.split(projectRoot + path.sep).join("").trim();
}

// Runs build/TSPsolver on POST /solve?instance=<name>&method=<name>&output=<path>, at most `timeLimit` seconds, then
// calls done({status, reply}). The method must be one TSPmethods lists; the instance, its .tsp found by instanceFile;
// the output, inside out/: a folder, where the solver names the tour <instance>-<method>.tour, or a file, kept as typed.
//   200 {printed, path, text}: the solver's line, the tour's path in the project, the tour's text
//   400 an unknown method, or an output elsewhere; 404 no .tsp for the instance
//   422 the solver's own refusal, as "not implemented yet"; 504 the time limit reached, the solver killed
function solve(query, timeLimit, done) {
    const method = query.get("method") || "";
    const names = describeMethods(3).methods.map((described) => described.name);
    if (!names.includes(method)) {
        return done({ status: 400, reply: { error: "no method " + method + ": the solver has " + names.join(", ") } });
    }
    const file = instanceFile(query.get("instance") || "");
    if (file === null) {
        return done({ status: 404, reply: { error: "the server finds no .tsp for this instance" } });
    }
    const output = checkedOutput(query.get("output") || "");
    if (output === null) {
        return done({ status: 400, reply: { error: "the tour must be written inside out/: a folder ending with /, or a .tour file" } });
    }
    const started = Date.now();
    childProcess.execFile(solverProgram, [file, output, "-m", method], { encoding: "utf8", timeout: timeLimit * 1000, killSignal: "SIGKILL" },
        (error, printed, complaint) => {
            const line = printed.match(/written to (.*)$/m);
            // Killed at the limit, Node says so; killed before the solver had even started, it may not: the time tells.
            if ((error !== null && error.killed) || (line === null && Date.now() - started >= timeLimit * 1000)) {
                return done({ status: 504, reply: { error: "stopped after " + timeLimit + " s, the server's time limit for a solve" } });
            }
            if (error !== null) {
                return done({ status: 422, reply: { error: inProject(complaint || error.message).replace(/^TSPsolver: /, "") } });
            }
            if (line === null) {
                return done({ status: 500, reply: { error: "the solver ended without saying where it wrote: " + inProject(printed + complaint) } });
            }
            const written = path.resolve(line[1].trim());
            let text;
            try {
                text = fileSystem.readFileSync(written, "utf8");
            } catch (readError) {
                return done({ status: 500, reply: { error: "the solver said it wrote the tour, which cannot be read: " + inProject(readError.message) } });
            }
            done({ status: 200, reply: { printed: inProject(printed), path: path.relative(projectRoot, written).split(path.sep).join("/"), text: text } });
        });
}

module.exports = { methodsAnswer: methodsAnswer, describeMethods: describeMethods, instanceFile: instanceFile, solve: solve };
