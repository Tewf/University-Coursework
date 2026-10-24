// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Turns a tour pasted by hand into positions of a graph, with the same checks as a .tour file.
// Needs tour-reader.js loaded first.

// The city order pasted in `text`, as positions 0 to n-1 of `graph`.
//   the text of a .tour file (it holds TOUR_SECTION): read as a file, from 1 whatever `firstNumber` says
//   otherwise city numbers separated by spaces, commas or new lines, counted from
//     `firstNumber`: 1 as in a .tour file, 0 as Tour in the code; a -1 ends the list, as in a file
//   an Error, worded as for a file, when it does not visit each city exactly once or crosses a missing edge
function readPastedTour(text, graph, firstNumber) {
    if (/\bTOUR_SECTION\b/.test(text)) {
        return readTour(text, graph);
    }
    var words = text.split(/[\s,]+/).filter(function (word) { return word !== ""; });
    var order = [];
    for (var i = 0; i < words.length && words[i] !== "-1"; i++) {
        if (!Number.isInteger(Number(words[i]))) {
            throw new Error("the pasted text holds \"" + words[i] + "\", not a city number");
        }
        order.push(Number(words[i]) - firstNumber);
    }
    if (order.length === 0) {
        throw new Error("nothing pasted: write city numbers, or paste a .tour file");
    }
    checkVisitsEachCityOnce(order, graph, firstNumber);
    checkFollowsEdges(order, graph, firstNumber);
    return order;
}
