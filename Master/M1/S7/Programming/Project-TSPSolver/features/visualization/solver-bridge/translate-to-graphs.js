// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Translates what is dropped into the page's graphs/ into graph files the page reads: a .tsp, through build/TSPgraph.
// Run with Node from anywhere: node features/visualization/solver-bridge/translate-to-graphs.js. Node's own modules only, no package.

const childProcess = require("child_process");
const fileSystem = require("fs");
const path = require("path");

// Where the page sits in the project, said once: every Node program reaches build/, solution/ and out/ from here.
const pageFolder = path.resolve(__dirname, "..");
const projectRoot = path.resolve(pageFolder, "..", "..");
// The page's folder as a path in the project, "features/visualization": how the page names the files it is told about.
const pageFolderInProject = path.relative(projectRoot, pageFolder).split(path.sep).join("/");
// The folder of graph files: data this program writes into, not code it loads.
const graphsFolder = path.join(pageFolder, "graphs");
const graphWriter = path.join(projectRoot, "build", "TSPgraph");

// Writes the graph of the .tsp `instanceFile` into `graphFile` through build/TSPgraph, then adds
// "translatedFrom": the .tsp's file name, as the first field, so TSPgraph's layout stays as it wrote it.
// Throws when TSPgraph refuses the instance, with its reason.
function translateInstance(instanceFile, graphFile) {
    childProcess.execFileSync(graphWriter, [instanceFile, graphFile], { encoding: "utf8", stdio: "pipe" });
    const written = fileSystem.readFileSync(graphFile, "utf8");
    const opening = written.indexOf("{") + 1;
    const marked = written.slice(0, opening) + "\n  \"translatedFrom\": " + JSON.stringify(path.basename(instanceFile))
        + "," + written.slice(opening);
    JSON.parse(marked); // never leave a file the page could not read
    fileSystem.writeFileSync(graphFile, marked);
}

// Translates every file of the graphs folder that is not a graph file yet, one line per file, then a summary.
// Returns the number of .tsp files TSPgraph refused.
function translateFolder() {
    const counts = { translated: 0, graphs: 0, unsupported: 0, refused: 0 };
    for (const name of fileSystem.readdirSync(graphsFolder).sort()) {
        const file = path.join(graphsFolder, name);
        // The folder's own files are never translated: its README, and the hidden ones, its .gitignore
        // and the server's session records.
        if (name === "README.md" || name.startsWith(".") || fileSystem.statSync(file).isDirectory()) {
            continue;
        }
        const extension = path.extname(name).toLowerCase();
        if (extension === ".json") {
            counts.graphs++;
            console.log("graph file, left as it is: " + name);
        } else if (extension === ".tsp") {
            const graphName = path.basename(name, path.extname(name)) + ".json";
            try {
                translateInstance(file, path.join(graphsFolder, graphName));
                counts.translated++;
                console.log("translated: " + name + " -> " + graphName);
            } catch (error) {
                counts.refused++;
                console.log("not translated: " + name + ", " + String(error.stderr || error.message).trim());
            }
        } else {
            counts.unsupported++;
            console.log("not supported format: " + name);
        }
    }
    console.log(counts.translated + " translated, " + counts.refused + " refused by TSPgraph, " + counts.unsupported
        + " not supported, " + counts.graphs + " graph files left as they are.");
    return counts.refused;
}

module.exports = { graphWriter: graphWriter, graphsFolder: graphsFolder, translateInstance: translateInstance,
    projectRoot: projectRoot, pageFolder: pageFolder, pageFolderInProject: pageFolderInProject };

if (require.main === module) {
    if (!fileSystem.existsSync(graphWriter)) {
        console.log("build/TSPgraph is missing: run bash build-TSPsolver.sh from the project root first.");
        process.exit(2);
    }
    process.exit(translateFolder() === 0 ? 0 : 1);
}
