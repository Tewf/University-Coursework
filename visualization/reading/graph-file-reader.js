// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Turns the text of a graph file, the JSON that build/TSPgraph writes, into a checked graph.
// The format is the contract of solution/include/InstanceReaderWriter/GraphWriter.h.

// True when `value` is an array of `length` finite numbers.
function isNumberRow(value, length) {
    return Array.isArray(value) && value.length === length && value.every(Number.isFinite);
}

// The graph in the graph-file `text`: {name, vertexCount, coordinates, geographic, weights}.
//   coordinates: n pairs [x, y], or null for an instance given by its weights alone
//   geographic: true when the pairs are GEO, x the latitude and y the longitude, both DDD.MM
//   weights: the lower triangle as written, row i holding weight(i, j) for every j < i
//   an Error naming the first thing that does not fit the format
function readGraphFile(text) {
    var file;
    try {
        file = JSON.parse(text);
    } catch (error) {
        throw new Error("not JSON, so not a graph file from TSPgraph");
    }
    if (file === null || typeof file.name !== "string") {
        throw new Error("no \"name\", so not a graph file from TSPgraph");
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
        weights: file.weights
    };
}
