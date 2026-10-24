// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The version of the page's code, one hash of its files' names and contents: the server takes it when it starts and
// tells it, with the files' hash now, so a page served by a server older than its files can say so.

const crypto = require("crypto");
const fileSystem = require("fs");
const path = require("path");

const pageFolder = path.resolve(__dirname, "..");
// The checks' own files, which neither the page nor the server runs: edited, they leave the version alone.
const checksOnly = /^(check-[^/\\]*|headless-chrome)\.js$/;

// The hash of the page's code as it is on disk now, 16 hexadecimal digits: every .html, .js and .css under the
// page's folder, its own server's included, but not graphs/ and tours/, hidden files or the checks' own files.
function pageFilesHash() {
    const hash = crypto.createHash("sha256");
    fileSystem.readdirSync(pageFolder, { recursive: true, withFileTypes: true })
        .filter((entry) => entry.isFile())
        .map((entry) => path.relative(pageFolder, path.join(entry.parentPath, entry.name)))
        .filter((relative) => /\.(html|js|css)$/.test(relative) && !checksOnly.test(relative)
            && !relative.split(path.sep).some((part) => part.startsWith(".")) && !/^(graphs|tours)[\\/]/.test(relative))
        .sort()
        .forEach((relative) => {
            hash.update(relative.split(path.sep).join("/") + "\0");
            hash.update(fileSystem.readFileSync(path.join(pageFolder, relative)));
            hash.update("\0");
        });
    return hash.digest("hex").slice(0, 16);
}

module.exports = { pageFilesHash: pageFilesHash };
