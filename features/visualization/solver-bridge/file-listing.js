// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The files the server may hand the page, read-only: the suggestions, by their path in the project (graphs by
// creation, tours by last access), and the provided instance of an exact name.

const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const pageScripts = require("../page-scripts.js");

// The page's own rule for the instance of a tour's name, as it is, then without its method.
const tourNames = pageScripts.loadPageScripts(["reading/tour-instance-names.js"]);

const projectRoot = translation.projectRoot;
// The folders the suggestions may name, by their path in the project, and the one kind of file each keeps.
// Only out/tours/ is read at any depth; the two momentary folders hold files directly.
const listedFolders = [
    { folder: translation.pageFolderInProject + "/graphs", extension: ".json", deep: false, kind: "graphs" },
    { folder: translation.pageFolderInProject + "/tours", extension: ".tour", deep: false, kind: "tours" },
    { folder: "out/tours", extension: ".tour", deep: true, kind: "tours" }
];
// When each tour was last opened through the server, served or copied: path in the project -> time in ms.
// Kept for the server's life; a tour never opened ranks by when it was written.
const lastAccess = new Map();

// The files of one listed folder, as {name, path, created, modified, accessed}: the name is the path in the
// project, the path is what the page asks for, the times are in ms. Hidden files, session records among them, never.
function filesOf(listed) {
    const folder = path.join(projectRoot, listed.folder);
    if (!fileSystem.existsSync(folder)) {
        return [];
    }
    return fileSystem.readdirSync(folder, { recursive: listed.deep })
        .map((name) => name.split(path.sep).join("/"))
        .filter((name) => name.endsWith(listed.extension) && !name.split("/").some((part) => part.startsWith(".")))
        .map((name) => ({ name: listed.folder + "/" + name, stat: fileSystem.statSync(path.join(folder, name)) }))
        .filter((file) => file.stat.isFile())
        .map((file) => ({ name: file.name, path: "files/" + file.name, created: file.stat.birthtimeMs || file.stat.mtimeMs,
            modified: file.stat.mtimeMs, accessed: lastAccess.get(file.name) || 0 }));
}

// The files of every listed folder of `kind`, "graphs" or "tours".
function filesOfKind(kind) {
    return listedFolders.filter((listed) => listed.kind === kind).flatMap(filesOf);
}

// The graph files of graphs/, the most recently created first: a graph translated again counts as new.
function listGraphs() {
    return filesOfKind("graphs").sort((first, second) => second.created - first.created);
}

// The tours of tours/ and out/tours/, the most recently opened first, then the most recently written.
function listTours() {
    return filesOfKind("tours").sort((first, second) => (second.accessed - first.accessed) || (second.modified - first.modified));
}

// The real file that `projectPath`, "out/tours/coord/gr48.tour" for instance, names: inside a listed folder,
// at the depth it allows, of its kind, not hidden, and truly there once every link and ".." is resolved; null otherwise.
function listedFile(projectPath) {
    const listed = listedFolders.find((candidate) => projectPath.startsWith(candidate.folder + "/"));
    if (listed === undefined) {
        return null;
    }
    const relative = projectPath.slice(listed.folder.length + 1);
    if ((!listed.deep && relative.includes("/")) || !relative.endsWith(listed.extension)) {
        return null;
    }
    try {
        const root = fileSystem.realpathSync(path.join(projectRoot, listed.folder));
        const file = fileSystem.realpathSync(path.resolve(root, relative));
        const inside = file.startsWith(root + path.sep) && !path.relative(root, file).split(path.sep).some((part) => part.startsWith("."));
        return inside && fileSystem.statSync(file).isFile() ? file : null;
    } catch (error) {
        return null;
    }
}

// The provided instance named `name`, "dantzig42" for solution/TSP-instances/lower_diag/dantzig42.tsp, at any depth
// under solution/TSP-instances/; a tour's name with its method finds it too, "dantzig42-trivial", the name as it is
// tried first. Null when none is, or when `name` is not a plain name.
function instanceNamed(name) {
    if (!/^[A-Za-z0-9._-]+$/.test(name)) {
        return null;
    }
    const instances = path.join(projectRoot, "solution", "TSP-instances");
    const files = fileSystem.readdirSync(instances, { recursive: true })
        .filter((relative) => relative.endsWith(".tsp") && !relative.split(path.sep).some((part) => part.startsWith(".")));
    for (const candidate of tourNames.instanceNameCandidates(name)) {
        const found = files.find((relative) => path.basename(relative) === candidate + ".tsp");
        if (found !== undefined) {
            return path.join(instances, found);
        }
    }
    return null;
}

// Remembers that the tour `projectPath` was opened now, so it comes first among the suggestions.
function recordAccess(projectPath) {
    lastAccess.set(projectPath, Date.now());
}

module.exports = { listGraphs: listGraphs, listTours: listTours, listedFile: listedFile, recordAccess: recordAccess, instanceNamed: instanceNamed };
