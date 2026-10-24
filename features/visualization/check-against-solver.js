// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Checks the page against the solver: on every instance, the length the page computes must be the one TSPsolver prints.
// Run with Node from anywhere: node features/visualization/check-against-solver.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");
const pageScripts = require("./page-scripts.js");

const projectRoot = translation.projectRoot;
const solver = path.join(projectRoot, "build", "TSPsolver");
const instancesFolder = path.join(projectRoot, "solution", "TSP-instances");
// The page's reading, measuring and placing code: what the check runs, exactly as the page does.
const checkedScripts = ["viewer-settings.js", "reading/graph-file-reader.js", "reading/graph-weights.js",
    "reading/tour-reader.js", "reading/pasted-tour-reader.js", "drawing/city-placement.js", "drawing/instance-drawing.js"];

// Every .tsp under `folder`, at any depth and sorted, so an instance added later is checked too.
function findInstances(folder) {
    return fileSystem.readdirSync(folder, { recursive: true })
        .filter((name) => name.endsWith(".tsp"))
        .sort()
        .map((name) => path.join(folder, name));
}

// The graphs and the tours are momentary: the check writes them into temporary folders of its own, removed when it
// ends however it ends, so it never leaves a file behind, nor touches one of graphs/ or out/ it did not write.
const momentaryGraphs = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-check-graphs-"));
const momentaryTours = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-check-tours-"));
process.on("exit", () => {
    fileSystem.rmSync(momentaryGraphs, { recursive: true, force: true });
    fileSystem.rmSync(momentaryTours, { recursive: true, force: true });
});

// Translates the instance into the momentary graphs, as translate-to-graphs.js does for a dropped .tsp, and has
// TSPsolver write its trivial tour into the momentary tours, under the instance's own subfolder: given that folder,
// the solver names the tour after the instance and the method, coord/berlin52-trivial.tour. Returns both paths and
// the length the solver printed.
function writeGraphAndTour(instanceFile) {
    const relative = path.relative(instancesFolder, instanceFile).replace(/\.tsp$/, "");
    const graphFile = path.join(momentaryGraphs, relative + ".json");
    const tourFolder = path.join(momentaryTours, path.dirname(relative)) + path.sep;
    const tourFile = path.join(tourFolder, path.basename(relative) + "-trivial.tour");
    translation.translateInstance(instanceFile, graphFile);
    const printed = childProcess.execFileSync(solver, [instanceFile, tourFolder, "-m", "trivial"], { encoding: "utf8" });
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

// A graph with a gap, as TSPgraph writes one held in an AdjacencyListGraph: four cities, the second and
// the fourth not joined. A tour across the gap must be refused, naming both; one around it, measured.
// Returns one [passed, description] pair per check.
function checkMissingEdges(page) {
    const graph = page.readGraphFile(JSON.stringify({ name: "gap", storage: "AdjacencyListGraph", complete: false,
        vertexCount: 4, weights: [[], [3], [4, 5], [6, null, 7]] }));
    const lengthOf = (text) => {
        try {
            return page.tourLength(graph, page.readPastedTour(text, graph, 1));
        } catch (error) {
            return "refused: " + error.message;
        }
    };
    const around = lengthOf("1 2 3 4");
    const across = lengthOf("1 2 4 3");
    return [
        [around === 3 + 5 + 7 + 6, "1 2 3 4 goes around the gap: length " + around],
        [across === "refused: the tour goes from city 2 to city 4, which the graph does not join", "1 2 4 3 crosses it: " + across],
        [page.placementInSpace(graph).positions.length === 4, "the four cities are placed, the gap bridged through the others"]
    ];
}

// What the drawing gets for `graph`: as many positions as vertices, placed from the weights.
function describeDrawing(page, graph) {
    const positions = page.placementInSpace(graph).positions;
    return { agrees: positions.length === graph.vertexCount, text: positions.length + " placed" };
}

for (const program of [translation.graphWriter, solver]) {
    if (!fileSystem.existsSync(program)) {
        console.log("build/" + path.basename(program) + " is missing: run bash build-TSPsolver.sh from the project root first.");
        process.exit(2);
    }
}
const page = pageScripts.loadPageScripts(checkedScripts);
let matches = 0;
let differences = 0;
let firstChecked = null;
console.log("instance".padEnd(26) + "cities".padStart(7) + "drawn".padStart(13) + "solver".padStart(10) + "page".padStart(10) + "  result");
for (const instanceFile of findInstances(instancesFolder)) {
    const name = path.relative(instancesFolder, instanceFile);
    try {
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
        console.log(name.padEnd(26) + String(graph.vertexCount).padStart(7) + drawing.text.padStart(13)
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
const gapChecks = checkMissingEdges(page);
console.log("\nmissing edges, on a four-city graph with a gap:");
gapChecks.forEach((check) => console.log((check[0] ? "  pass  " : "  FAIL  ") + check[1]));
const gapPassed = gapChecks.filter((check) => check[0]).length;
console.log("\n" + (matches + differences) + " instances: " + matches + " match, " + differences + " differ; paste box: "
    + pastePassed + " of " + pasteChecks.length + " checks pass; missing edges: " + gapPassed + " of " + gapChecks.length + ".");
process.exit(differences === 0 && pasteChecks.length > 0 && pastePassed === pasteChecks.length
    && gapPassed === gapChecks.length ? 0 : 1);
