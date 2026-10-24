// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The momentary files of graphs/ and tours/, removed when a server starts and when it ends: those this session
// wrote, recorded in memory and on disk, and every file marked as a translation or a copy, whoever wrote it.
// A file without the mark, put there by hand, is never overwritten or removed.

const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");

const graphsFolder = translation.graphsFolder;
// The files are named by their path in the page's folder: "graphs/gr48.json", "tours/mine.tour".
const visualizationFolder = translation.pageFolder;
const pageFolderInProject = translation.pageFolderInProject;
const writablePath = /^(graphs\/[A-Za-z0-9._-]+\.(tsp|json)|tours\/[A-Za-z0-9._-]+\.tour)$/;
// One record per server process, named by its process number: .serve-page-session-<pid>.json in graphs/.
// It starts with a dot, so git, the translator and a person browsing the folder pass it by.
const recordPrefix = ".serve-page-session-";

// True when the process numbered `processNumber` is still running.
function isRunning(processNumber) {
    try {
        process.kill(processNumber, 0);
        return true;
    } catch (error) {
        return error.code === "EPERM";
    }
}

// Removes the files `names` lists that are still there; returns the names removed. A name in a record is
// the path in the page's folder of a file the server wrote, in graphs/ or tours/ and nowhere deeper: anything else is passed by.
function removeListed(names) {
    return names.filter((name) => {
        const file = path.join(visualizationFolder, name);
        if (!writablePath.test(name) || !fileSystem.existsSync(file)) {
            return false;
        }
        fileSystem.rmSync(file);
        return true;
    });
}

// The first line of a tour copied into tours/ by posted-files.js: a TSPLIB comment, which every tour reader passes by.
// It names no folder, so it stays true wherever the page is moved.
const tourCopyMark = "COMMENT : a copy kept by the tour viewer's server, solver-bridge/posted-files.js, momentary";

// The .tsp a graph file names in its "translatedFrom", the translator's mark, put first by translate-to-graphs.js;
// null for a graph without the mark. Only the file's head is read: the mark opens it.
function translatedFrom(graphFile) {
    const head = Buffer.alloc(400);
    const descriptor = fileSystem.openSync(graphFile, "r");
    const length = fileSystem.readSync(descriptor, head, 0, head.length, 0);
    fileSystem.closeSync(descriptor);
    const found = head.toString("utf8", 0, length).match(/^\{\s*"translatedFrom": "([A-Za-z0-9._-]+\.tsp)"/);
    return found === null ? null : found[1];
}

// True when the tour file starts with the copy mark.
function isMarkedCopy(tourFile) {
    return fileSystem.readFileSync(tourFile, "utf8").split(/\r?\n/, 1)[0] === tourCopyMark;
}

// Every marked file there now, as paths in the page's folder: each graph carrying "translatedFrom" and the .tsp it
// names beside it, whoever translated them, and each tour copy carrying the mark.
function markedFiles() {
    const inFolder = (folder, extension) => fileSystem.readdirSync(path.join(visualizationFolder, folder))
        .filter((name) => name.endsWith(extension) && !name.startsWith(".")).map((name) => folder + "/" + name);
    const marked = [];
    inFolder("graphs", ".json").forEach((name) => {
        const instance = translatedFrom(path.join(visualizationFolder, name));
        if (instance !== null) {
            marked.push(name, "graphs/" + instance);
        }
    });
    inFolder("tours", ".tour").filter((name) => isMarkedCopy(path.join(visualizationFolder, name))).forEach((name) => marked.push(name));
    return marked;
}

// Removes what the records of sessions no longer running list, then those records, and says so.
function removeLeftovers() {
    for (const recordName of fileSystem.readdirSync(graphsFolder).filter((name) => name.startsWith(recordPrefix))) {
        const processNumber = Number(recordName.slice(recordPrefix.length).replace(/\.json$/, ""));
        if (processNumber === process.pid || isRunning(processNumber)) {
            continue;
        }
        const recordFile = path.join(graphsFolder, recordName);
        let names = [];
        try {
            names = JSON.parse(fileSystem.readFileSync(recordFile, "utf8"));
        } catch (error) {
            names = [];
        }
        const removed = removeListed(names);
        fileSystem.rmSync(recordFile);
        console.log("A session that ended without cleaning (process " + processNumber + ") left "
            + (removed.length > 0 ? removed.join(", ") : "nothing") + " in " + pageFolderInProject + "/: removed.");
    }
}

// Starts this session: the leftovers of ended sessions and every marked file removed first, then every file it
// writes recorded, and all of them, with every marked file, removed when the server ends, by Ctrl+C (SIGINT),
// SIGTERM or a normal exit.
//   mayWrite(name): true when the file `name`, "graphs/gr48.json" for instance, is free, this session's own,
//     or marked; a file put there by hand, without the mark, is never overwritten
//   recordWritten(name): records `name` before it is written, so a crash during the write still lists it
function startSession() {
    removeLeftovers();
    const stale = removeListed(markedFiles());
    if (stale.length > 0) {
        console.log("Removed at start, momentary files an earlier server or translation left: " + stale.join(", ") + ".");
    }
    const recordFile = path.join(graphsFolder, recordPrefix + process.pid + ".json");
    const written = new Set();
    const saveRecord = () => fileSystem.writeFileSync(recordFile, JSON.stringify([...written]));
    let ended = false;
    const end = () => {
        if (ended) {
            return;
        }
        ended = true;
        const removed = removeListed([...new Set([...written, ...markedFiles()])]);
        fileSystem.rmSync(recordFile, { force: true });
        console.log("Session ended: removed " + (removed.length > 0 ? removed.join(", ") : "nothing") + " from " + pageFolderInProject + "/.");
    };
    process.on("exit", end);
    for (const signal of ["SIGINT", "SIGTERM"]) {
        process.on(signal, () => {
            end();
            process.exit(0);
        });
    }
    saveRecord();
    return {
        mayWrite: (name) => written.has(name) || !fileSystem.existsSync(path.join(visualizationFolder, name)) || markedFiles().includes(name),
        recordWritten: (name) => {
            written.add(name);
            saveRecord();
        }
    };
}

module.exports = { startSession: startSession, tourCopyMark: tourCopyMark };
