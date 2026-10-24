// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Checks the page against the solver: on every instance, the length the page computes must be the one TSPsolver prints.
// Run with Node from anywhere: node visualization/check-against-solver.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const path = require("path");
const virtualMachine = require("vm");
const translation = require("./graphs/translate-to-graphs.js");

const projectRoot = path.resolve(__dirname, "..");
const solver = path.join(projectRoot, "build", "TSPsolver");
const instancesFolder = path.join(projectRoot, "solution", "TSP-instances");
const pageScripts = ["viewer-settings.js", "reading/graph-file-reader.js", "reading/graph-weights.js",
    "reading/tour-reader.js", "reading/pasted-tour-reader.js", "drawing/instance-drawing.js"];

// The page's reading, measuring and placing code, loaded as the browser loads it: plain scripts sharing one global scope.
function loadPageScripts() {
    const page = virtualMachine.createContext({});
    for (const file of pageScripts) {
        virtualMachine.runInContext(fileSystem.readFileSync(path.join(__dirname, file), "utf8"), page, { filename: file });
    }
    return page;
}

// Every .tsp under `folder`, at any depth and sorted, so an instance added later is checked too.
function findInstances(folder) {
    return fileSystem.readdirSync(folder, { recursive: true })
        .filter((name) => name.endsWith(".tsp"))
        .sort()
        .map((name) => path.join(folder, name));
}

// Translates the instance into graphs/<name>.json, as translate-to-graphs.js does for a dropped .tsp, and
// writes its trivial tour into out/tours/, under the instance's own subfolder. Returns both paths and the length the solver printed.
function writeGraphAndTour(instanceFile) {
    const graphFile = path.join(translation.graphsFolder, path.basename(instanceFile, ".tsp") + ".json");
    const tourFile = path.join(projectRoot, "out", "tours", path.relative(instancesFolder, instanceFile).replace(/\.tsp$/, ".tour"));
    translation.translateInstance(instanceFile, graphFile);
    const printed = childProcess.execFileSync(solver, [instanceFile, tourFile, "-m", "trivial"], { encoding: "utf8" });
    const found = printed.match(/tour length (\d+)/);
    return { graphFile: graphFile, tourFile: tourFile, length: found !== null ? Number(found[1]) : null };
}

// The paste box on `graph`: one tour, a rotation of the trivial one so its length is the same,
// pasted as numbers from 1 and from 0. Returns one [passed, description] pair per check.
function checkPasteReader(page, graph, solverLength) {
    const rotated = Array.from({ length: graph.vertexCount }, (_, i) => (i + 1) % graph.vertexCount);
    const fromOne = rotated.map((city) => city + 1).join(", ");
    const fromZero = rotated.join("\n");
    const lengthOf = (text, firstNumber) => page.tourLength(graph, page.readPastedTour(text, graph, firstNumber));
    let refusal = "accepted";
    try {
        page.readPastedTour(fromZero, graph, 1);
    } catch (error) {
        refusal = "refused: " + error.message;
    }
    return [
        [lengthOf(fromOne, 1) === solverLength, "numbers from 1, commas: length " + lengthOf(fromOne, 1)],
        [lengthOf(fromZero, 0) === solverLength, "numbers from 0, new lines: length " + lengthOf(fromZero, 0)],
        [JSON.stringify(page.readPastedTour(fromOne, graph, 1)) === JSON.stringify(rotated), "both give the same order"],
        [refusal.startsWith("refused"), "the from-0 list read as from 1 is " + refusal]
    ];
}

// What the drawing gets for `graph`: as many positions as vertices, or none for a graph without coordinates.
function describeDrawing(page, graph) {
    const positions = page.drawingPositions(graph);
    if (positions === null) {
        return { agrees: graph.coordinates === null, text: "none" };
    }
    return { agrees: positions.length === graph.vertexCount, text: String(positions.length) };
}

for (const program of [translation.graphWriter, solver]) {
    if (!fileSystem.existsSync(program)) {
        console.log("build/" + path.basename(program) + " is missing: run bash build-TSPsolver.sh from the project root first.");
        process.exit(2);
    }
}
const page = loadPageScripts();
let matches = 0;
let differences = 0;
let firstChecked = null;
const namesSeen = new Set();
console.log("instance".padEnd(26) + "cities".padStart(7) + "drawn".padStart(7) + "solver".padStart(10) + "page".padStart(10) + "  result");
for (const instanceFile of findInstances(instancesFolder)) {
    const name = path.relative(instancesFolder, instanceFile);
    try {
        // graphs/ is flat: two instances of one name would share a graph file.
        if (namesSeen.has(path.basename(instanceFile))) {
            throw new Error("another instance has this name, and graphs/ holds one file per name");
        }
        namesSeen.add(path.basename(instanceFile));
        const written = writeGraphAndTour(instanceFile);
        const graph = page.readGraphFile(fileSystem.readFileSync(written.graphFile, "utf8"));
        const length = page.tourLength(graph, page.readTour(fileSystem.readFileSync(written.tourFile, "utf8"), graph));
        const drawing = describeDrawing(page, graph);
        const agrees = length === written.length && drawing.agrees && graph.translatedFrom === path.basename(instanceFile);
        if (agrees) {
            matches++;
        } else {
            differences++;
        }
        if (firstChecked === null) {
            firstChecked = { graph: graph, length: written.length, name: name };
        }
        console.log(name.padEnd(26) + String(graph.vertexCount).padStart(7) + drawing.text.padStart(7)
            + String(written.length).padStart(10) + String(length).padStart(10) + (agrees ? "  match" : "  DIFFERS"));
    } catch (error) {
        differences++;
        console.log(name.padEnd(26) + "  FAILED: " + error.message.split("\n")[0]);
    }
}
const pasteChecks = firstChecked !== null ? checkPasteReader(page, firstChecked.graph, firstChecked.length) : [];
console.log("\npaste box, on " + (firstChecked !== null ? firstChecked.name : "no instance") + ":");
pasteChecks.forEach((check) => console.log((check[0] ? "  pass  " : "  FAIL  ") + check[1]));
const pastePassed = pasteChecks.filter((check) => check[0]).length;
console.log("\n" + (matches + differences) + " instances: " + matches + " match, " + differences + " differ; paste box: "
    + pastePassed + " of " + pasteChecks.length + " checks pass.");
process.exit(differences === 0 && pasteChecks.length > 0 && pastePassed === pasteChecks.length ? 0 : 1);
