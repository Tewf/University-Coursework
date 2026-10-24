// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Turns the text of a TSPLIB 95 .tour file into the order of its cities, as positions of a graph.

// Reads the KEYWORD : VALUE lines up to the one `isSectionStart` accepts.
// Returns {entries: keyword -> value, section: that keyword, rest: the text after it}.
function readSpecification(text, isSectionStart) {
    var lines = text.split(/\r?\n/);
    var entries = {};
    for (var lineIndex = 0; lineIndex < lines.length; lineIndex++) {
        // "DIMENSION: 17" and "DIMENSION : 17" both occur: split at the first colon.
        var colon = lines[lineIndex].indexOf(":");
        var keyword = (colon < 0 ? lines[lineIndex] : lines[lineIndex].slice(0, colon)).trim();
        if (isSectionStart(keyword)) {
            return { entries: entries, section: keyword, rest: lines.slice(lineIndex + 1).join("\n") };
        }
        entries[keyword] = colon < 0 ? "" : lines[lineIndex].slice(colon + 1).trim();
    }
    return { entries: entries, section: null, rest: "" };
}

// Refuses `order`, positions from 0, unless it visits each city of `graph` exactly once.
// The Error names the city as the person counted: `firstNumber` is 1 for a .tour file, 0 for Tour in the code.
function checkVisitsEachCityOnce(order, graph, firstNumber) {
    if (order.length > graph.vertexCount) {
        throw new Error("the tour lists " + order.length + " cities, the instance has " + graph.vertexCount
            + ": they do not belong together");
    }
    var visited = new Array(graph.vertexCount).fill(false);
    for (var i = 0; i < order.length; i++) {
        var city = order[i];
        if (city < 0 || city >= graph.vertexCount) {
            throw new Error("the tour visits city " + (city + firstNumber) + ", outside "
                + firstNumber + " to " + (graph.vertexCount - 1 + firstNumber));
        }
        if (visited[city]) {
            throw new Error("the tour visits city " + (city + firstNumber) + " twice");
        }
        visited[city] = true;
    }
    var missing = visited.indexOf(false);
    if (missing >= 0) {
        throw new Error("the tour visits " + order.length + " of the " + graph.vertexCount
            + " cities; city " + (missing + firstNumber) + " is missing");
    }
}

// The city order of the .tour `text`, as positions 0 to n-1 of `graph`.
//   TOUR_SECTION: city numbers from 1, as the solver writes them, until -1 or EOF
//   an Error when it does not belong to the graph: another DIMENSION, or a city twice, missing or out of range
function readTour(text, graph) {
    var specification = readSpecification(text, function (keyword) {
        return keyword === "TOUR_SECTION";
    });
    if (specification.section === null) {
        throw new Error("no TOUR_SECTION, so not a .tour file");
    }
    var declared = specification.entries.DIMENSION;
    if (declared !== undefined && Number(declared) !== graph.vertexCount) {
        throw new Error("the tour is for " + declared + " cities, the instance has " + graph.vertexCount
            + ": they do not belong together");
    }
    // Line breaks fall anywhere, as for >> in the solver's reader: the section is read word by word.
    var words = specification.rest.split(/\s+/).filter(function (word) { return word !== ""; });
    var order = [];
    for (var i = 0; i < words.length && words[i] !== "-1" && words[i] !== "EOF"; i++) {
        if (!Number.isInteger(Number(words[i]))) {
            throw new Error("TOUR_SECTION holds \"" + words[i] + "\", not a city number");
        }
        order.push(Number(words[i]) - 1);
    }
    checkVisitsEachCityOnce(order, graph, 1);
    return order;
}
