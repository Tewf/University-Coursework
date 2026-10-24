// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The files one server session writes into graphs/ and tours/: recorded, in memory and on disk, and removed when the session ends.
// A session killed before it could clean leaves its record; the next session removes what that record lists.

const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");

const graphsFolder = translation.graphsFolder;
// The files are named by their path in visualization/: "graphs/gr48.json", "tours/mine.tour".
const visualizationFolder = path.resolve(__dirname, "..");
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
// the path in visualization/ of a file the server wrote, in graphs/ or tours/ and nowhere deeper: anything else is passed by.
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
            + (removed.length > 0 ? removed.join(", ") : "nothing") + " in visualization/: removed.");
    }
}

// Starts this session: the leftovers of ended sessions removed first, then every file it writes recorded,
// and all of them removed when the server ends, by Ctrl+C (SIGINT), SIGTERM or a normal exit.
//   mayWrite(name): true when the file `name`, "graphs/gr48.json" for instance, is free or this session's own;
//     a file put there otherwise is never overwritten
//   recordWritten(name): records `name` before it is written, so a crash during the write still lists it
function startSession() {
    removeLeftovers();
    const recordFile = path.join(graphsFolder, recordPrefix + process.pid + ".json");
    const written = new Set();
    const saveRecord = () => fileSystem.writeFileSync(recordFile, JSON.stringify([...written]));
    let ended = false;
    const end = () => {
        if (ended) {
            return;
        }
        ended = true;
        const removed = removeListed([...written]);
        fileSystem.rmSync(recordFile, { force: true });
        console.log("Session ended: removed " + (removed.length > 0 ? removed.join(", ") : "nothing") + " from visualization/.");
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
        mayWrite: (name) => written.has(name) || !fileSystem.existsSync(path.join(visualizationFolder, name)),
        recordWritten: (name) => {
            written.add(name);
            saveRecord();
        }
    };
}

module.exports = { startSession: startSession };
