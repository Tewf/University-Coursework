// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Runs the solver's own programs for the page, directly, never through a shell: build/TSPmethods for the methods and
// their costs on an instance's size, and the instance a panel's graph came from.

const childProcess = require("child_process");
const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const fileListing = require("./file-listing.js");

const projectRoot = translation.projectRoot;
const methodsProgram = path.join(projectRoot, "build", "TSPmethods");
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

module.exports = { methodsAnswer: methodsAnswer, describeMethods: describeMethods, instanceFile: instanceFile };
