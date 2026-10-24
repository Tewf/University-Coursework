// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Checks the springs: one city dragged far away, then let go; the drawn edges' lengths against the weights, held and settled.
// Run with Node from anywhere: node features/visualization/check-force-layout.js. Node's own modules only, no package.

const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const translation = require("./solver-bridge/translate-to-graphs.js");
const pageScripts = require("./page-scripts.js");

const instancesFolder = path.join(translation.projectRoot, "solution", "TSP-instances");
const checkedInstances = ["lower_diag/gr17.tsp", "coord/berlin52.tsp", "lower_diag/dantzig42.tsp"];
// Below this correlation the layout would mislead more than it shows, as for the placement. PROVISIONAL.
const smallestCorrelation = 0.9;
// The drag, in animation frames, one tick each, as the browser runs it: the city carried a drawing's width away
// from the layout's middle in half a second, held there a second and a half, then let go. PROVISIONAL.
const carryingFrames = 30;
const holdingFrames = 90;
const momentaryGraphs = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-force-graphs-"));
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

// The correlation, over every edge of `graph`, of its drawn length with its weight, the cities where the page draws them now.
function drawnAgainstWeights(page, graph) {
    const positions = page.cityPositions(graph);
    const pairs = [];
    for (let first = 1; first < graph.vertexCount; first++) {
        for (let second = 0; second < first; second++) {
            const weight = page.weightBetween(graph, first, second);
            if (weight !== null) {
                pairs.push([Math.hypot(positions[first].x - positions[second].x, positions[first].y - positions[second].y), weight]);
            }
        }
    }
    return correlation(pairs);
}

// Drags the first city of `graph` through the page's own functions, ticking by hand where the browser's frames would:
// {held, settled, millisecondsPerTick, backWithin}, the correlation at the end of the hold and once the layout has
// cooled, and then the farthest any city is from its placed position, in drawing pixels.
function dragFirstCity(page, graph) {
    const start = page.cityPositions(graph);
    const middle = { x: page.viewerSettings.drawingWidth / 2, y: page.viewerSettings.drawingHeight / 2 };
    const away = Math.hypot(start[0].x - middle.x, start[0].y - middle.y) || 1;
    const reach = page.viewerSettings.drawingWidth;
    const target = { x: start[0].x + (start[0].x - middle.x) / away * reach, y: start[0].y + (start[0].y - middle.y) / away * reach };
    page.holdCity(graph, 0, start[0], () => {});
    const simulation = page.forceLayouts.get(graph).simulation.stop();
    const clock = process.hrtime.bigint();
    for (let frame = 1; frame <= carryingFrames + holdingFrames; frame++) {
        const carried = Math.min(1, frame / carryingFrames);
        page.moveHeldCity(graph, 0, { x: start[0].x + (target.x - start[0].x) * carried, y: start[0].y + (target.y - start[0].y) * carried });
        simulation.tick();
    }
    const millisecondsPerTick = Number(process.hrtime.bigint() - clock) / 1e6 / (carryingFrames + holdingFrames);
    const held = drawnAgainstWeights(page, graph);
    page.releaseCity(graph, 0);
    while (simulation.alpha() >= simulation.alphaMin()) {
        simulation.tick();
    }
    const backWithin = Math.max(...page.cityPositions(graph).map((position, city) => Math.hypot(position.x - start[city].x, position.y - start[city].y)));
    return { held: held, settled: drawnAgainstWeights(page, graph), millisecondsPerTick: millisecondsPerTick, backWithin: backWithin };
}

const page = pageScripts.loadPageScripts(["third-party/d3-dispatch/d3-dispatch.min.js", "third-party/d3-quadtree/d3-quadtree.min.js",
    "third-party/d3-timer/d3-timer.min.js", "third-party/d3-force/d3-force.min.js", "viewer-settings.js", "reading/graph-file-reader.js",
    "reading/graph-weights.js", "drawing/city-placement.js", "drawing/drawing-navigation.js", "drawing/instance-drawing.js", "drawing/force-layout.js"]);
let passed = 0;
console.log("instance".padEnd(26) + "cities".padStart(7) + "placed".padStart(9) + "held".padStart(9) + "settled".padStart(9) + "ms/tick".padStart(9) + "back, px".padStart(10) + "  result");
for (const relative of checkedInstances) {
    const graphFile = path.join(momentaryGraphs, path.basename(relative, ".tsp") + ".json");
    translation.translateInstance(path.join(instancesFolder, relative), graphFile);
    const graph = page.readGraphFile(fileSystem.readFileSync(graphFile, "utf8"));
    const placed = drawnAgainstWeights(page, graph);
    const drag = dragFirstCity(page, graph);
    const ok = drag.held >= smallestCorrelation && drag.settled >= smallestCorrelation;
    passed += ok ? 1 : 0;
    console.log(relative.padEnd(26) + String(graph.vertexCount).padStart(7) + placed.toFixed(4).padStart(9) + drag.held.toFixed(4).padStart(9)
        + drag.settled.toFixed(4).padStart(9) + drag.millisecondsPerTick.toFixed(2).padStart(9) + drag.backWithin.toFixed(1).padStart(10)
        + (ok ? "  pass" : "  FAIL"));
}
console.log("\nsprings: " + passed + " of " + checkedInstances.length + " instances keep a correlation of at least " + smallestCorrelation
    + " between drawn edge lengths and weights, the first city dragged a drawing's width away, held, and let go.");
process.exit(passed === checkedInstances.length ? 0 : 1);
