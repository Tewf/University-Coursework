// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Checks the springs in the real page: one city dragged far away, then let go; the edges' 3D lengths against the weights, held and settled.
// Run with Node from anywhere: node features/visualization/check-force-layout.js. Node's own modules, and Chrome to run the page headless.

const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const url = require("url");
const translation = require("./solver-bridge/translate-to-graphs.js");
const pageScripts = require("./page-scripts.js");
const headlessChrome = require("./headless-chrome.js");

const instancesFolder = path.join(translation.projectRoot, "solution", "TSP-instances");
const checkedInstances = ["lower_diag/gr17.tsp", "coord/berlin52.tsp", "lower_diag/dantzig42.tsp"];
// Below this correlation the layout would mislead more than it shows, as for the placement. PROVISIONAL.
const smallestCorrelation = 0.9;
// Let go, the dragged city must stay at least this fraction of its drag away from its placement: the drag deforms the
// graph and the shape stays, nothing pulls it back. PROVISIONAL.
const smallestStay = 0.5;
// The drag, as a hand would: the city carried half the drawing's width away from the middle in half a second,
// in 30 moves, held there a second and a half, then let go. PROVISIONAL.
const carryingMoves = 30;
const holdingMilliseconds = 1500;
// The longest the layout may take to settle once let go, in ms, before the check gives up. PROVISIONAL.
const longestSettling = 60000;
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

// The correlation, over every edge of `graph`, of its length in 3D with its weight, the cities at `positions`, [x, y, z].
function drawnAgainstWeights(reader, graph, positions) {
    const pairs = [];
    for (let first = 1; first < graph.vertexCount; first++) {
        for (let second = 0; second < first; second++) {
            const weight = reader.weightBetween(graph, first, second);
            if (weight !== null) {
                pairs.push([Math.hypot(...positions[first].map((coordinate, axis) => coordinate - positions[second][axis])), weight]);
            }
        }
    }
    return correlation(pairs);
}

// What the page needs to say, as expressions evaluated in it: the panel's drawing, its cities, the first city on screen.
const drawingExpression = "drawingOf(document.querySelector('.instance-panel .drawing'))";
const positionsExpression = drawingExpression + ".nodes.map((node) => [node.x, node.y, node.z])";
const firstCityOnScreen = "(() => { const drawing = " + drawingExpression + "; const node = drawing.nodes[0];"
    + " const box = drawing.element.querySelector('canvas').getBoundingClientRect();"
    + " const at = drawing.forceGraph.graph2ScreenCoords(node.x, node.y, node.z);"
    + " return { x: box.left + at.x, y: box.top + at.y, middleX: box.left + box.width / 2, middleY: box.top + box.height / 2, width: box.width }; })()";
// The frames' intervals while the city is held, recorded by the page itself.
const startFrames = "(() => { window.checkFrames = []; const frame = (time) => { if (window.checkFrames) { window.checkFrames.push(time); requestAnimationFrame(frame); } }; requestAnimationFrame(frame); })()";
const stopFrames = "(() => { const times = window.checkFrames; window.checkFrames = null;"
    + " const gaps = times.slice(1).map((time, index) => time - times[index]).sort((a, b) => a - b); return gaps[Math.floor(gaps.length / 2)]; })()";

// Waits until no city of the page's drawing moves by more than a thousandth of a unit in half a second.
async function settle(page) {
    const started = Date.now();
    let before = await page.evaluate(positionsExpression);
    while (Date.now() - started < longestSettling) {
        await headlessChrome.sleep(500);
        const now = await page.evaluate(positionsExpression);
        if (now.every((position, city) => Math.hypot(...position.map((coordinate, axis) => coordinate - before[city][axis])) < 1e-3)) {
            return now;
        }
        before = now;
    }
    return before;
}

// Opens `graphFile` in the page, drags its first city as a hand would, and measures:
// {placed, held, settled, followed, frameMilliseconds}, the correlations before, at the end of the hold and once settled,
// how far the others moved on average for the dragged city's one, and the median frame while it was held.
async function dragFirstCity(browser, reader, graphFile) {
    const graph = reader.readGraphFile(fileSystem.readFileSync(graphFile, "utf8"));
    const page = await headlessChrome.openPage(browser, url.pathToFileURL(path.join(__dirname, "index.html")).href, 1440, 900);
    try {
        await page.chooseFiles("#graph-files", [graphFile]);
        await headlessChrome.sleep(2500);
        const before = await page.evaluate(positionsExpression);
        const start = await page.evaluate(firstCityOnScreen);
        const away = Math.hypot(start.x - start.middleX, start.y - start.middleY) || 1;
        const reach = start.width / 2;
        const end = { x: start.x + (start.x - start.middleX) / away * reach, y: start.y + (start.y - start.middleY) / away * reach };
        await page.mouse("mouseMoved", start.x, start.y);
        await page.evaluate(startFrames);
        await page.mouse("mousePressed", start.x, start.y);
        for (let move = 1; move <= carryingMoves; move++) {
            await page.mouse("mouseMoved", start.x + (end.x - start.x) * move / carryingMoves, start.y + (end.y - start.y) * move / carryingMoves);
            await headlessChrome.sleep(500 / carryingMoves);
        }
        await headlessChrome.sleep(holdingMilliseconds);
        const held = await page.evaluate(positionsExpression);
        const frameMilliseconds = await page.evaluate(stopFrames);
        await page.mouse("mouseReleased", end.x, end.y);
        const settled = await settle(page);
        const moved = (city) => Math.hypot(...held[city].map((coordinate, axis) => coordinate - before[city][axis]));
        const othersMoved = held.slice(1).reduce((sum, position, index) => sum + moved(index + 1), 0) / (held.length - 1);
        return {
            placed: drawnAgainstWeights(reader, graph, before), held: drawnAgainstWeights(reader, graph, held),
            settled: drawnAgainstWeights(reader, graph, settled), dragged: moved(0), followed: othersMoved / (moved(0) || 1),
            stayed: Math.hypot(...settled[0].map((coordinate, axis) => coordinate - before[0][axis])) / (moved(0) || 1),
            frameMilliseconds: frameMilliseconds, errors: page.errors
        };
    } finally {
        page.close();
    }
}

(async () => {
    const browser = headlessChrome.findBrowser();
    if (browser === null) {
        console.log("No Chrome or Chromium on the PATH (" + "google-chrome, chromium" + "): this check runs the page in one.");
        process.exit(2);
    }
    const reader = pageScripts.loadPageScripts(["reading/graph-file-reader.js", "reading/graph-weights.js"]);
    let passed = 0;
    console.log("instance".padEnd(26) + "cities".padStart(7) + "placed".padStart(9) + "held".padStart(9) + "settled".padStart(9)
        + "followed".padStart(10) + "stayed".padStart(8) + "frame, ms".padStart(11) + "  result");
    for (const relative of checkedInstances) {
        const graphFile = path.join(momentaryGraphs, path.basename(relative, ".tsp") + ".json");
        translation.translateInstance(path.join(instancesFolder, relative), graphFile);
        const drag = await dragFirstCity(browser, reader, graphFile);
        const ok = drag.dragged > 0 && drag.held >= smallestCorrelation && drag.settled >= smallestCorrelation
            && drag.stayed >= smallestStay && drag.errors.length === 0;
        passed += ok ? 1 : 0;
        console.log(relative.padEnd(26) + String(reader.readGraphFile(fileSystem.readFileSync(graphFile, "utf8")).vertexCount).padStart(7)
            + drag.placed.toFixed(4).padStart(9) + drag.held.toFixed(4).padStart(9) + drag.settled.toFixed(4).padStart(9)
            + ((drag.followed * 100).toFixed(0) + "%").padStart(10) + ((drag.stayed * 100).toFixed(0) + "%").padStart(8) + drag.frameMilliseconds.toFixed(1).padStart(11) + (ok ? "  pass" : "  FAIL"));
        drag.errors.forEach((error) => console.log("  the page threw: " + error));
    }
    console.log("\nsprings: " + passed + " of " + checkedInstances.length + " instances keep a correlation of at least " + smallestCorrelation
        + " between the edges' 3D lengths and the weights, the first city dragged half the drawing away, held, and let go,"
        + " and the dragged city stays at least " + (smallestStay * 100) + "% of its drag away once settled.");
    process.exit(passed === checkedInstances.length ? 0 : 1);
})();
