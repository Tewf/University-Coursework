// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Turns the text of a graph file, the JSON that build/TSPgraph writes, into a checked graph.
// The format is the contract of solution/include/InstanceReaderWriter/GraphWriter.h.

// An Error saying the file is not a graph file at all, so the page can say what to do with it.
function notAGraphFile(reason) {
    var error = new Error(reason);
    error.isNotAGraphFile = true;
    return error;
}

// True when `value` is an array of `length` finite numbers.
function isNumberRow(value, length) {
    return Array.isArray(value) && value.length === length && value.every(Number.isFinite);
}

// The graph in the graph-file `text`: {name, vertexCount, coordinates, geographic, weights, translatedFrom}.
//   coordinates: n pairs [x, y], or null for an instance given by its weights alone
//   geographic: true when the pairs are GEO, x the latitude and y the longitude, both DDD.MM
//   weights: the lower triangle as written, row i holding weight(i, j) for every j < i
//   translatedFrom: the file solver-bridge/translate-to-graphs.js translated, or null
//   not JSON, or no vertexCount and weights: an Error marked isNotAGraphFile
//   a graph file that does not fit the format: an Error naming the first thing wrong
function readGraphFile(text) {
    var file;
    try {
        file = JSON.parse(text);
    } catch (error) {
        throw notAGraphFile("not JSON");
    }
    if (file === null || typeof file !== "object" || !("vertexCount" in file) || !("weights" in file)) {
        throw notAGraphFile("JSON without vertexCount and weights");
    }
    if (typeof file.name !== "string") {
        throw new Error("no \"name\"");
    }
    var vertexCount = file.vertexCount;
    if (!(Number.isInteger(vertexCount) && vertexCount > 0)) {
        throw new Error("\"vertexCount\" is not a positive integer");
    }
    if (file.coordinates !== null && !(Array.isArray(file.coordinates) && file.coordinates.length === vertexCount
            && file.coordinates.every(function (pair) { return isNumberRow(pair, 2); }))) {
        throw new Error("\"coordinates\" is neither null nor " + vertexCount + " pairs of numbers");
    }
    if (!(Array.isArray(file.weights) && file.weights.length === vertexCount
            && file.weights.every(function (row, i) { return isNumberRow(row, i); }))) {
        throw new Error("\"weights\" is not a lower triangle of " + vertexCount + " rows, row i holding i weights");
    }
    return {
        name: file.name,
        vertexCount: vertexCount,
        coordinates: file.coordinates,
        geographic: file.geographic === true,
        weights: file.weights,
        translatedFrom: typeof file.translatedFrom === "string" ? file.translatedFrom : null
    };
}
