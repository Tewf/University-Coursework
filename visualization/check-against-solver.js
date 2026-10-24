// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Checks the page against the solver: on every instance, the length the page computes must be the one TSPsolver prints.
// Run with Node from anywhere: node visualization/check-against-solver.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const path = require("path");
const virtualMachine = require("vm");

const projectRoot = path.resolve(__dirname, "..");
const solver = path.join(projectRoot, "build", "TSPsolver");
const instancesFolder = path.join(projectRoot, "solution", "TSP-instances");
const toursFolder = path.join(projectRoot, "out", "tours");

// The page's reading and measuring code, loaded as the browser loads it: plain scripts sharing one global scope.
function loadPageScripts() {
    const page = virtualMachine.createContext({});
    for (const file of ["tsplib-distances.js", "tsplib-reader.js", "pasted-tour-reader.js"]) {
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

// Runs the solver's trivial method on `instanceFile`; the tour goes to out/tours/, under the
// instance's own subfolder and name. Returns the tour file and the length the solver printed.
function solveTrivially(instanceFile) {
    const tourFile = path.join(toursFolder, path.relative(instancesFolder, instanceFile).replace(/\.tsp$/, ".tour"));
    const printed = childProcess.execFileSync(solver, [instanceFile, tourFile, "-m", "trivial"], { encoding: "utf8" });
    const found = printed.match(/tour length (\d+)/);
    return { tourFile: tourFile, length: found !== null ? Number(found[1]) : null };
}

// The paste box on `instance`: one tour, a rotation of the trivial one so its length is the same,
// pasted as numbers from 1 and from 0. Returns one line per check, each true when it passed.
function checkPasteReader(page, instance, solverLength) {
    const rotated = Array.from({ length: instance.cityCount }, (_, i) => (i + 1) % instance.cityCount);
    const fromOne = rotated.map((city) => city + 1).join(", ");
    const fromZero = rotated.join("\n");
    const lengthOf = (text, firstNumber) => page.tourLength(instance, page.readPastedTour(text, instance, firstNumber));
    let refusal = "accepted";
    try {
        page.readPastedTour(fromZero, instance, 1);
    } catch (error) {
        refusal = "refused: " + error.message;
    }
    return [
        [lengthOf(fromOne, 1) === solverLength, "numbers from 1, commas: length " + lengthOf(fromOne, 1)],
        [lengthOf(fromZero, 0) === solverLength, "numbers from 0, new lines: length " + lengthOf(fromZero, 0)],
        [JSON.stringify(page.readPastedTour(fromOne, instance, 1)) === JSON.stringify(rotated), "both give the same order"],
        [refusal.startsWith("refused"), "the from-0 list read as from 1 is " + refusal]
    ];
}

if (!fileSystem.existsSync(solver)) {
    console.log("build/TSPsolver is missing: run bash build-TSPsolver.sh from the project root first.");
    process.exit(2);
}
const page = loadPageScripts();
let matches = 0;
let differences = 0;
let firstChecked = null;
console.log("instance".padEnd(30) + "cities".padStart(7) + "  weights ".padEnd(10) + "solver".padStart(10) + "page".padStart(10) + "  result");
for (const instanceFile of findInstances(instancesFolder)) {
    const name = path.relative(instancesFolder, instanceFile);
    try {
        const solved = solveTrivially(instanceFile);
        const instance = page.readInstance(fileSystem.readFileSync(instanceFile, "utf8"));
        const length = page.tourLength(instance, page.readTour(fileSystem.readFileSync(solved.tourFile, "utf8"), instance));
        const same = length === solved.length;
        if (same) {
            matches++;
        } else {
            differences++;
        }
        if (firstChecked === null) {
            firstChecked = { instance: instance, length: solved.length, name: name };
        }
        console.log(name.padEnd(30) + String(instance.cityCount).padStart(7) + "  " + instance.weightType.padEnd(8)
            + String(solved.length).padStart(10) + String(length).padStart(10) + (same ? "  match" : "  DIFFERS"));
    } catch (error) {
        differences++;
        console.log(name.padEnd(30) + "  FAILED: " + error.message.split("\n")[0]);
    }
}
const pasteChecks = firstChecked !== null ? checkPasteReader(page, firstChecked.instance, firstChecked.length) : [];
console.log("\npaste box, on " + (firstChecked !== null ? firstChecked.name : "no instance") + ":");
pasteChecks.forEach((check) => console.log((check[0] ? "  pass  " : "  FAIL  ") + check[1]));
const pastePassed = pasteChecks.filter((check) => check[0]).length;
console.log("\n" + (matches + differences) + " instances: " + matches + " match, " + differences + " differ; paste box: "
    + pastePassed + " of " + pasteChecks.length + " checks pass.");
process.exit(differences === 0 && pasteChecks.length > 0 && pastePassed === pasteChecks.length ? 0 : 1);
