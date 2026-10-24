// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// What the page posts to its server: a .tsp to translate into graphs/, a provided instance to translate by its name,
// a tour from the local disk to copy into tours/.
// Every file written is the session's, and marked, momentary; a file of that name put there by hand is left alone.

const fileSystem = require("fs");
const path = require("path");
const translation = require("./translate-to-graphs.js");
const fileListing = require("./file-listing.js");
const momentaryFiles = require("./momentary-files.js");

const visualizationFolder = translation.pageFolder;
const projectRoot = translation.projectRoot;
// How the page names a file it is told about: its path in the project, "features/visualization/graphs/gr48.json".
const inProject = (name) => translation.pageFolderInProject + "/" + name;

// Reads the body of `request`, at most `largest` bytes, then calls whenRead(body), or whenTooLarge() past
// the limit. Past it, the rest is read and dropped, so the answer still reaches the page.
function readBody(request, largest, whenRead, whenTooLarge) {
    const chunks = [];
    let received = 0;
    request.on("data", (chunk) => {
        received += chunk.length;
        if (received <= largest) {
            chunks.push(chunk);
        }
    });
    request.on("end", () => (received > largest ? whenTooLarge() : whenRead(Buffer.concat(chunks))));
}

// The answer when one of `names`, paths in the page's folder, holds a file the session did not write: 409,
// that file left alone. Null when every name is free or the session's own.
function takenAnswer(session, names) {
    const taken = names.find((name) => !session.mayWrite(name));
    return taken === undefined ? null
        : { status: 409, reply: { error: inProject(taken) + " is already there and was not written by this server: it is left alone" } };
}

// Makes `name`, a path in the page's folder, ready to be written by the session: recorded first, so a crash still
// lists it, and removed, so a file written again counts as created anew. Returns its full path.
function prepareSessionFile(session, name) {
    session.recordWritten(name);
    const file = path.join(visualizationFolder, name);
    fileSystem.rmSync(file, { force: true });
    return file;
}

// Translates the .tsp `body`, named `name`, into graphs/: the .tsp and its graph written there, both the session's.
// Returns {status, reply}: 200 and {path, graph}, or 409 when a file put there by hand holds one of the names.
function translateInto(session, name, body) {
    const instanceName = "graphs/" + name;
    const graphName = instanceName.replace(/\.tsp$/, ".json");
    const taken = takenAnswer(session, [instanceName, graphName]);
    if (taken !== null) {
        return taken;
    }
    const instanceFile = prepareSessionFile(session, instanceName);
    fileSystem.writeFileSync(instanceFile, body);
    const graphFile = prepareSessionFile(session, graphName);
    translation.translateInstance(instanceFile, graphFile);
    return { status: 200, reply: { path: inProject(graphName), graph: JSON.parse(fileSystem.readFileSync(graphFile, "utf8")) } };
}

// The posts, by path: the names each accepts, and what it does with a body accepted; each returns {status, reply}.
const posts = {
    "/translate": {
        acceptedName: /^[A-Za-z0-9._-]+\.tsp$/,
        handle: (session, name, body) => translateInto(session, name, body)
    },
    // A tour chosen as an instance names one: the provided instance of that name, or of that name without its method,
    // read, never written, then translated under the instance's own name.
    "/translate-instance": {
        acceptedName: /^[A-Za-z0-9._-]+$/,
        handle: (session, name) => {
            const instance = fileListing.instanceNamed(name);
            return instance === null ? { status: 404, reply: { error: "no instance of that name" } }
                : translateInto(session, path.basename(instance), fileSystem.readFileSync(instance));
        }
    },
    "/copy-tour": {
        acceptedName: /^[A-Za-z0-9._-]+\.tour$/,
        handle: (session, name, body) => {
            const tourName = "tours/" + name;
            const taken = takenAnswer(session, [tourName]);
            if (taken !== null) {
                return taken;
            }
            // The copy carries the mark on its first line, so any server can tell it from a tour put there by hand.
            fileSystem.writeFileSync(prepareSessionFile(session, tourName), momentaryFiles.tourCopyMark + "\n" + body);
            fileListing.recordAccess(inProject(tourName));
            return { status: 200, reply: { path: inProject(tourName) } };
        }
    }
};

// Answers a POST to `pathname` for the file `name`, through reply(status, object); false when no post has that path.
//   a name the post does not accept: 400 "not supported format"; a body over `largest` bytes: 413
//   TSPgraph refusing the .tsp: 422 and its reason, with only the part of a path inside the project
function receivePost(request, pathname, name, session, largest, reply) {
    const post = posts[pathname];
    if (post === undefined) {
        return false;
    }
    if (!post.acceptedName.test(name)) {
        request.resume();
        reply(400, { error: "not supported format" });
        return true;
    }
    readBody(request, largest, (body) => {
        try {
            const result = post.handle(session, name, body);
            reply(result.status, result.reply);
        } catch (error) {
            reply(422, { error: String(error.stderr || error.message).trim().split(projectRoot + path.sep).join("") });
        }
    }, () => reply(413, { error: "the file is larger than the server accepts" }));
    return true;
}

module.exports = { receivePost: receivePost };
