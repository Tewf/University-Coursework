// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Turns the text of a TSPLIB 95 .tsp or .tour file into data, cities by position, as the solver's reader does.
// Needs tsplib-distances.js loaded first, to refuse a weight type the solver refuses.

// Hands out the whitespace-separated words of `text` one at a time, as >> does
// in solution/src/InstanceReaderWriter/InstanceReader.cpp: line breaks fall anywhere.
function makeWordReader(text) {
    var words = text.trim().split(/\s+/);
    var position = 0;
    return {
        // The next word, or null when there is none left.
        nextWord: function () {
            if (position >= words.length || words[position] === "") {
                return null;
            }
            position++;
            return words[position - 1];
        },
        // The next word as a number; an Error saying `whatIsMissing` otherwise.
        nextNumber: function (whatIsMissing) {
            var word = this.nextWord();
            if (word === null || !Number.isFinite(Number(word))) {
                throw new Error(whatIsMissing);
            }
            return Number(word);
        }
    };
}

// Reads `count` lines of "index x y" into {x, y}. The index is skipped, so a
// city is its line's position: a generated instance numbered from 0 reads as one from 1.
function readCoordinates(wordReader, count, sectionName) {
    var cities = [];
    for (var i = 0; i < count; i++) {
        var whatIsMissing = sectionName + " has fewer cities than DIMENSION says";
        wordReader.nextNumber(whatIsMissing);
        var x = wordReader.nextNumber(whatIsMissing);
        var y = wordReader.nextNumber(whatIsMissing);
        cities.push({ x: x, y: y });
    }
    return cities;
}

// Reads a LOWER_DIAG_ROW section into a full symmetric matrix: row r holds r + 1 weights, the diagonal last.
function readLowerDiagonalRows(wordReader, count) {
    var weights = [];
    for (var i = 0; i < count; i++) {
        weights.push(new Array(count).fill(0));
    }
    for (var row = 0; row < count; row++) {
        for (var column = 0; column <= row; column++) {
            var weight = wordReader.nextNumber("EDGE_WEIGHT_SECTION has fewer weights than DIMENSION needs");
            if (row !== column) {
                weights[row][column] = weight;
                weights[column][row] = weight;
            }
        }
    }
    return weights;
}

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

// The instance in the .tsp `text`: {name, cityCount, weightType, coordinates, weights, displayCoordinates}.
//   NODE_COORD_SECTION: cityCount "index x y" lines into coordinates, for the EDGE_WEIGHT_TYPE (EUC_2D when absent)
//   EDGE_WEIGHT_SECTION, LOWER_DIAG_ROW only: weights as given, then displayCoordinates if a DISPLAY_DATA_SECTION follows
//   a part the file does not give is null; anything the solver refuses: an Error with the reason
function readInstance(text) {
    var specification = readSpecification(text, function (keyword) {
        return keyword === "NODE_COORD_SECTION" || keyword === "EDGE_WEIGHT_SECTION";
    });
    var entries = specification.entries;
    var instance = {
        name: entries.NAME || "(no NAME)",
        cityCount: Number(entries.DIMENSION),
        weightType: entries.EDGE_WEIGHT_TYPE || "EUC_2D",
        coordinates: null,
        weights: null,
        displayCoordinates: null
    };
    if (!(Number.isInteger(instance.cityCount) && instance.cityCount > 0)) {
        throw new Error("no positive DIMENSION, so not a .tsp file");
    }
    var wordReader = makeWordReader(specification.rest);
    if (specification.section === "NODE_COORD_SECTION") {
        distanceFunctionForWeightType(instance.weightType);
        instance.coordinates = readCoordinates(wordReader, instance.cityCount, "NODE_COORD_SECTION");
    } else if (specification.section === "EDGE_WEIGHT_SECTION") {
        if (entries.EDGE_WEIGHT_FORMAT !== "LOWER_DIAG_ROW") {
            throw new Error("unsupported EDGE_WEIGHT_FORMAT: " + entries.EDGE_WEIGHT_FORMAT);
        }
        instance.weights = readLowerDiagonalRows(wordReader, instance.cityCount);
        if (wordReader.nextWord() === "DISPLAY_DATA_SECTION") {
            instance.displayCoordinates = readCoordinates(wordReader, instance.cityCount, "DISPLAY_DATA_SECTION");
        }
    } else {
        throw new Error("no NODE_COORD_SECTION or EDGE_WEIGHT_SECTION, so not a .tsp file");
    }
    return instance;
}

// Refuses `order`, positions from 0, unless it visits each city of `instance` exactly once.
// The Error names the city as the person counted: `firstNumber` is 1 for a .tour file, 0 for Tour in the code.
function checkVisitsEachCityOnce(order, instance, firstNumber) {
    if (order.length > instance.cityCount) {
        throw new Error("the tour lists " + order.length + " cities, the instance has " + instance.cityCount
            + ": they do not belong together");
    }
    var visited = new Array(instance.cityCount).fill(false);
    for (var i = 0; i < order.length; i++) {
        var city = order[i];
        if (city < 0 || city >= instance.cityCount) {
            throw new Error("the tour visits city " + (city + firstNumber) + ", outside "
                + firstNumber + " to " + (instance.cityCount - 1 + firstNumber));
        }
        if (visited[city]) {
            throw new Error("the tour visits city " + (city + firstNumber) + " twice");
        }
        visited[city] = true;
    }
    var missing = visited.indexOf(false);
    if (missing >= 0) {
        throw new Error("the tour visits " + order.length + " of the " + instance.cityCount
            + " cities; city " + (missing + firstNumber) + " is missing");
    }
}

// The city order of the .tour `text`, as positions 0 to n-1 of `instance`.
//   TOUR_SECTION: city numbers from 1, as the solver writes them, until -1 or EOF
//   an Error when it does not belong to the instance: another DIMENSION, or a city twice, missing or out of range
function readTour(text, instance) {
    var specification = readSpecification(text, function (keyword) {
        return keyword === "TOUR_SECTION";
    });
    if (specification.section === null) {
        throw new Error("no TOUR_SECTION, so not a .tour file");
    }
    var declared = specification.entries.DIMENSION;
    if (declared !== undefined && Number(declared) !== instance.cityCount) {
        throw new Error("the tour is for " + declared + " cities, the instance has " + instance.cityCount
            + ": they do not belong together");
    }
    var wordReader = makeWordReader(specification.rest);
    var order = [];
    var word = wordReader.nextWord();
    while (word !== null && word !== "-1" && word !== "EOF") {
        if (!Number.isInteger(Number(word))) {
            throw new Error("TOUR_SECTION holds \"" + word + "\", not a city number");
        }
        order.push(Number(word) - 1);
        word = wordReader.nextWord();
    }
    checkVisitsEachCityOnce(order, instance, 1);
    return order;
}
