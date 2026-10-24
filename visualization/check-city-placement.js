// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Checks the city placement: on every instance, with its coordinates taken away, the placed cities' distances against the weights.
// Run with Node from anywhere: node visualization/check-city-placement.js. Node's own modules only, no package.

const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");
const pageScripts = require("./page-scripts.js");

const instancesFolder = path.resolve(__dirname, "..", "solution", "TSP-instances");
// Below this correlation the layout would mislead more than it shows. PROVISIONAL.
const smallestCorrelation = 0.9;
// Placing is quadratic per iteration: larger instances have coordinates, and are not placed by the page.
const largestPlaced = 400;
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

// For every two joined cities of `graph`: [the distance between their placed positions, their weight].
function distancesAgainstWeights(page, graph) {
    const placed = page.placeCities(graph);
    const pairs = [];
    for (let first = 1; first < graph.vertexCount; first++) {
        for (let second = 0; second < first; second++) {
            const weight = page.weightBetween(graph, first, second);
            if (weight !== null) {
                pairs.push([Math.hypot(placed[first][0] - placed[second][0], placed[first][1] - placed[second][1]), weight]);
            }
        }
    }
    return pairs;
}

const page = pageScripts.loadPageScripts(["reading/graph-file-reader.js", "reading/graph-weights.js", "drawing/city-placement.js"]);
let passed = 0;
let checked = 0;
console.log("instance".padEnd(26) + "cities".padStart(7) + "  coordinates".padEnd(16) + "correlation".padStart(12) + "  result");
for (const relative of fileSystem.readdirSync(instancesFolder, { recursive: true }).filter((name) => name.endsWith(".tsp")).sort()) {
    const graphFile = path.join(momentaryGraphs, relative.replace(/\.tsp$/, ".json"));
    translation.translateInstance(path.join(instancesFolder, relative), graphFile);
    const graph = page.readGraphFile(fileSystem.readFileSync(graphFile, "utf8"));
    const given = graph.coordinates !== null ? "taken away" : "none";
    if (graph.vertexCount > largestPlaced) {
        console.log(relative.padEnd(26) + String(graph.vertexCount).padStart(7) + "  " + given.padEnd(14) + "  skipped: larger than " + largestPlaced);
        continue;
    }
    graph.coordinates = null;
    const value = correlation(distancesAgainstWeights(page, graph));
    const ok = value >= smallestCorrelation;
    checked++;
    passed += ok ? 1 : 0;
    console.log(relative.padEnd(26) + String(graph.vertexCount).padStart(7) + "  " + given.padEnd(14)
        + value.toFixed(4).padStart(12) + (ok ? "  pass" : "  BELOW " + smallestCorrelation));
}
console.log("\ncity placement: " + passed + " of " + checked + " instances placed with a correlation of at least " + smallestCorrelation + ".");
process.exit(passed === checked ? 0 : 1);
