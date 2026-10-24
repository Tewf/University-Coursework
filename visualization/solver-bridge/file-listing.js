// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The files the page may suggest, newest first: the graph files in graphs/ and the tours under out/tours/, read-only.

const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");

const graphsFolder = translation.graphsFolder;
// Where check-against-solver.js and TSPsolver runs put their tours: data, read here, never written.
const toursFolder = path.resolve(__dirname, "..", "..", "out", "tours");

// The files of `folder` that `accept` keeps, at any depth when `deep`, as {name, path, modified}: the name
// relative to the folder, the path the page asks the server for, under `prefix`, and the time of the last change.
// Hidden files, a server's session records among them, are never listed. Newest first.
function listFolder(folder, deep, prefix, accept) {
    if (!fileSystem.existsSync(folder)) {
        return [];
    }
    return fileSystem.readdirSync(folder, { recursive: deep })
        .map((name) => name.split(path.sep).join("/"))
        .filter((name) => accept(name) && !name.split("/").some((part) => part.startsWith(".")))
        .filter((name) => fileSystem.statSync(path.join(folder, name)).isFile())
        .map((name) => ({ name: name, path: prefix + name, modified: fileSystem.statSync(path.join(folder, name)).mtimeMs }))
        .sort((first, second) => second.modified - first.modified);
}

// The graph files of graphs/, directly in it: what the server translated this session, or what was put there.
function listGraphs() {
    return listFolder(graphsFolder, false, "graphs/", (name) => name.endsWith(".json"));
}

// The .tour files under out/tours/, at any depth.
function listTours() {
    return listFolder(toursFolder, true, "tours/", (name) => name.endsWith(".tour"));
}

// The real file of `folder` that `relative` names, when it is one `accept` keeps, not hidden, and truly inside
// the folder once every link and ".." is resolved; null otherwise.
function fileInside(folder, relative, accept) {
    try {
        const root = fileSystem.realpathSync(folder);
        const file = fileSystem.realpathSync(path.resolve(root, relative));
        const inside = file.startsWith(root + path.sep) && !path.relative(root, file).split(path.sep).some((part) => part.startsWith("."));
        return inside && accept(file) && fileSystem.statSync(file).isFile() ? file : null;
    } catch (error) {
        return null;
    }
}

// The tour file a suggestion names, "coord/burma14.tour" for instance, or null.
function tourFile(relative) {
    return fileInside(toursFolder, relative, (file) => file.endsWith(".tour"));
}

// The graph file a suggestion names, "burma14.json" for instance, directly in graphs/, or null.
function graphFile(relative) {
    return relative.includes("/") ? null : fileInside(graphsFolder, relative, (file) => file.endsWith(".json"));
}

module.exports = { listGraphs: listGraphs, listTours: listTours, tourFile: tourFile, graphFile: graphFile };
