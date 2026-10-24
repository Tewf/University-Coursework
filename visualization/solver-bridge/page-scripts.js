// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Loads some of the page's plain scripts into one Node context, as the browser loads them, so Node programs share the page's code.

const fileSystem = require("fs");
const path = require("path");
const virtualMachine = require("vm");

const visualizationFolder = path.resolve(__dirname, "..");

// A context holding what `files` define, paths relative to visualization/, loaded in that order into
// one global scope: viewerSettings, readGraphFile and the others become its properties.
function loadPageScripts(files) {
    const page = virtualMachine.createContext({});
    for (const file of files) {
        virtualMachine.runInContext(fileSystem.readFileSync(path.join(visualizationFolder, file), "utf8"), page, { filename: file });
    }
    return page;
}

module.exports = { loadPageScripts: loadPageScripts, visualizationFolder: visualizationFolder };
