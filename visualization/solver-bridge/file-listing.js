// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The files the page may suggest, read-only, by their path in the project: graphs by creation, tours by last access.

const fileSystem = require("fs");
const path = require("path");

const projectRoot = path.resolve(__dirname, "..", "..");
// The folders the suggestions may name, by their path in the project, and the one kind of file each keeps.
// Only out/tours/ is read at any depth; the two momentary folders hold files directly.
const listedFolders = [
    { folder: "visualization/graphs", extension: ".json", deep: false, kind: "graphs" },
    { folder: "visualization/tours", extension: ".tour", deep: false, kind: "tours" },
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

// Remembers that the tour `projectPath` was opened now, so it comes first among the suggestions.
function recordAccess(projectPath) {
    lastAccess.set(projectPath, Date.now());
}

module.exports = { listGraphs: listGraphs, listTours: listTours, listedFile: listedFile, recordAccess: recordAccess };
