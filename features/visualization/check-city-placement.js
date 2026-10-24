// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Checks the city placement: on every instance, the placed cities' distances against the weights, in 3D as drawn and in
// the plane of its first two axes, as the 2D drawing was; and the time it takes.
// Run with Node from anywhere: node features/visualization/check-city-placement.js. Node's own modules only, no package.

const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");
const pageScripts = require("./page-scripts.js");

const instancesFolder = path.join(translation.projectRoot, "solution", "TSP-instances");
// Below this correlation the layout would mislead more than it shows. PROVISIONAL.
const smallestCorrelation = 0.9;
// The longest a placement may take, in ms, before the page would need to place progressively. PROVISIONAL.
const longestPlacement = 2000;
const momentaryGraphs = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-placement-graphs-"));
process.on("exit", () => fileSystem.rmSync(momentaryGraphs, { recursive: true, force: true }));

// Pearson's correlation of the pairs [x, y] in `pairs`.
function correlation(pairs) {
    const mean = (index) => pairs.reduce((sum, pair) => sum + pair[index], 0) / pairs.length;
    const meanX = mean(0);
    const meanY = mean(1);
    let covariance = 0;
    let varianceX = 0;
    let varianceY = 0;
    for (const [x, y] of pairs) {
        covariance += (x - meanX) * (y - meanY);
        varianceX += (x - meanX) * (x - meanX);
        varianceY += (y - meanY) * (y - meanY);
    }
    return covariance / Math.sqrt(varianceX * varianceY);
}

// For every two joined cities of `graph`: [the distance between their placed positions, their weight],
// the positions taken on their first `axes` axes: 3 as drawn, 2 for the plane.
function distancesAgainstWeights(page, graph, axes) {
    const placed = page.placeCities(graph);
    const pairs = [];
    for (let first = 1; first < graph.vertexCount; first++) {
        for (let second = 0; second < first; second++) {
            const weight = page.weightBetween(graph, first, second);
            if (weight !== null) {
                const offsets = placed[first].slice(0, axes).map((coordinate, axis) => coordinate - placed[second][axis]);
                pairs.push([Math.hypot(...offsets), weight]);
            }
        }
    }
    return pairs;
}

const page = pageScripts.loadPageScripts(["reading/graph-file-reader.js", "reading/graph-weights.js", "drawing/city-placement.js"]);
let passed = 0;
let checked = 0;
console.log("instance".padEnd(26) + "cities".padStart(7) + "time, ms".padStart(10) + "in 2D".padStart(9) + "in 3D".padStart(9) + "  result");
for (const relative of fileSystem.readdirSync(instancesFolder, { recursive: true }).filter((name) => name.endsWith(".tsp")).sort()) {
    const graphFile = path.join(momentaryGraphs, relative.replace(/\.tsp$/, ".json"));
    translation.translateInstance(path.join(instancesFolder, relative), graphFile);
    const graph = page.readGraphFile(fileSystem.readFileSync(graphFile, "utf8"));
    const start = process.hrtime.bigint();
    page.placeCities(graph);
    const milliseconds = Number(process.hrtime.bigint() - start) / 1e6;
    const inPlane = correlation(distancesAgainstWeights(page, graph, 2));
    const value = correlation(distancesAgainstWeights(page, graph, 3));
    const ok = value >= smallestCorrelation && milliseconds <= longestPlacement;
    checked++;
    passed += ok ? 1 : 0;
    console.log(relative.padEnd(26) + String(graph.vertexCount).padStart(7) + milliseconds.toFixed(0).padStart(10)
        + inPlane.toFixed(4).padStart(9) + value.toFixed(4).padStart(9) + (ok ? "  pass" : "  FAIL"));
}
console.log("\ncity placement: " + passed + " of " + checked + " instances placed in 3D with a correlation of at least " + smallestCorrelation
    + ", each within " + longestPlacement + " ms; the 2D column, for comparison, is not checked.");
process.exit(passed === checked ? 0 : 1);
