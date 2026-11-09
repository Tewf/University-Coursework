// Generated with Claude Code (Anthropic) on 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Checks the first view in the real page: several instances opened at once, each panel brought into view, every city
// on its canvas and the drawing filling it. A panel framed before its first frame once opened as an empty drawing.
// Run with Node from anywhere: node features/visualization/check-first-view.js. Node's own modules, and Chrome.

const fileSystem = require("fs");
const operatingSystem = require("os");
const path = require("path");
const url = require("url");
const translation = require("./solver-bridge/translate-to-graphs.js");
const headlessChrome = require("./headless-chrome.js");

const instancesFolder = path.join(translation.projectRoot, "solution", "TSP-instances");
// One of each storage and size: the first panel opens in view, the two others below it, out of view.
const checkedInstances = ["coord/berlin52.tsp", "lower_diag/gr17.tsp", "coord/pr299.tsp"];
// The windows, as width and height in CSS pixels: a laptop's, a desktop's, a small one. The panel's shape follows.
const windows = [[1920, 1080], [1440, 900], [1280, 720]];
// The fault was a race, seen in up to a third of the runs: each window is tried this many times. PROVISIONAL.
const roundsPerWindow = 2;
// The drawing must fill at least this fraction of the canvas, along the axis it fills most. PROVISIONAL.
const smallestFill = 0.5;
// Time for the panels to open, and for one brought into view to draw its first frames, in ms. PROVISIONAL.
const openingMilliseconds = 3000;
const scrollingMilliseconds = 1500;
const momentaryGraphs = fileSystem.mkdtempSync(path.join(operatingSystem.tmpdir(), "tsp-first-view-"));
process.on("exit", () => fileSystem.rmSync(momentaryGraphs, { recursive: true, force: true }));

// The panel number `index` as the reader sees it: its name, its cities outside the canvas, and the share of the
// canvas the cities span, across and down.
const viewOfPanel = (index) => "(() => { const element = document.querySelectorAll('.instance-panel .drawing')[" + index + "];"
    + " const drawing = drawingOf(element); const box = element.querySelector('canvas').getBoundingClientRect();"
    + " const points = drawing.nodes.map((node) => drawing.forceGraph.graph2ScreenCoords(node.x, node.y, node.z));"
    + " const xs = points.map((point) => point.x); const ys = points.map((point) => point.y);"
    + " return { name: drawing.graph.name,"
    + " outside: points.filter((point) => point.x < 0 || point.y < 0 || point.x > box.width || point.y > box.height).length,"
    + " across: (Math.max(...xs) - Math.min(...xs)) / box.width, down: (Math.max(...ys) - Math.min(...ys)) / box.height }; })()";

// Opens every graph of `graphFiles` at once in a window `width` by `height`, brings each panel into view in turn,
// and returns what each shows, in order.
async function firstViews(browser, graphFiles, width, height) {
    const page = await headlessChrome.openPage(browser, url.pathToFileURL(path.join(__dirname, "index.html")).href, width, height);
    try {
        await page.chooseFiles("#graph-files", graphFiles);
        await headlessChrome.sleep(openingMilliseconds);
        const views = [];
        for (let index = 0; index < graphFiles.length; index++) {
            await page.evaluate("document.querySelectorAll('.instance-panel')[" + index + "].scrollIntoView()");
            await headlessChrome.sleep(scrollingMilliseconds);
            views.push(await page.evaluate(viewOfPanel(index)));
        }
        if (page.errors.length > 0) {
            throw new Error("the page threw: " + page.errors[0]);
        }
        return views;
    } finally {
        page.close();
    }
}

async function main() {
    const browser = headlessChrome.findBrowser();
    if (!fileSystem.existsSync(translation.graphWriter) || browser === null) {
        console.log(browser === null ? "No Chrome or Chromium on the PATH: install one to run this check."
            : "Build first: bash build-TSPsolver.sh, from the project root.");
        process.exit(1);
    }
    const graphFiles = checkedInstances.map((instance) => {
        const graphFile = path.join(momentaryGraphs, path.basename(instance, ".tsp") + ".json");
        translation.translateInstance(path.join(instancesFolder, instance), graphFile);
        return graphFile;
    });
    let failures = 0;
    for (const [width, height] of windows) {
        for (let round = 1; round <= roundsPerWindow; round++) {
            for (const view of await firstViews(browser, graphFiles, width, height)) {
                const fill = Math.max(view.across, view.down);
                const good = view.outside === 0 && fill >= smallestFill;
                failures += good ? 0 : 1;
                console.log((good ? "ok    " : "FAIL  ") + width + "x" + height + " round " + round + "  " + view.name.padEnd(10)
                    + view.outside + " cities outside, filling " + Math.round(fill * 100) + "% of the canvas");
            }
        }
    }
    console.log(failures === 0 ? "Every first view shows every city." : failures + " first view(s) wrong.");
    process.exit(failures === 0 ? 0 : 1);
}

main().catch((error) => {
    console.error(error.message);
    process.exit(1);
});
