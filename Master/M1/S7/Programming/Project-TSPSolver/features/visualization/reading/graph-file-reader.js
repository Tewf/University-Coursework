// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Turns the text of a graph file, the JSON that build/TSPgraph writes, into a checked graph.
// The format is the contract of solution/include/InstanceReaderWriter/GraphWriter.h.

// An Error saying the file is not a graph file at all, so the page can say what to do with it.
function notAGraphFile(reason) {
    var error = new Error(reason);
    error.isNotAGraphFile = true;
    return error;
}

// True when `value` is a row of `length` weights: each a finite number, or null where two cities are not joined.
function isWeightRow(value, length) {
    return Array.isArray(value) && value.length === length && value.every(function (weight) {
        return weight === null || Number.isFinite(weight);
    });
}

// The graph in the graph-file `text`: {name, storage, complete, vertexCount, weights, translatedFrom}. The file holds no
// coordinates: every graph is placed from its weights, and its cities moved by hand.
//   storage: the class that held it in the solver, CompleteMatrixGraph for instance, or "storage not given"
//   complete: whether every two cities are joined, or null when the file does not say
//   weights: the lower triangle as written, row i holding weight(i, j) for every j < i, null where not joined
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
    if (!(Array.isArray(file.weights) && file.weights.length === vertexCount
            && file.weights.every(function (row, i) { return isWeightRow(row, i); }))) {
        throw new Error("\"weights\" is not a lower triangle of " + vertexCount + " rows, row i holding i weights or nulls");
    }
    return {
        name: file.name,
        storage: typeof file.storage === "string" ? file.storage : "storage not given",
        complete: typeof file.complete === "boolean" ? file.complete : null,
        vertexCount: vertexCount,
        weights: file.weights,
        translatedFrom: typeof file.translatedFrom === "string" ? file.translatedFrom : null
    };
}
