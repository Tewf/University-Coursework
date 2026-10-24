// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Weights of a graph read from a graph file: between two cities, and summed along a closed tour.
// The page computes no distance of its own: every weight is the one the solver wrote.

// The weight between two cities given by position from 0; 0 from a city to itself; null when the
// graph does not join them. The file holds the lower triangle only, so the larger position picks the row.
function weightBetween(graph, firstCity, secondCity) {
    if (firstCity > secondCity) {
        return graph.weights[firstCity][secondCity];
    }
    if (secondCity > firstCity) {
        return graph.weights[secondCity][firstCity];
    }
    return 0;
}

// The length of the closed tour `order` on `graph`, a tour the readers have checked follows its edges; 0 below two cities.
//   length = sum over i of weight(order[i], order[i+1]), plus weight(last, first)
function tourLength(graph, order) {
    if (order.length < 2) {
        return 0;
    }
    var length = 0;
    for (var i = 0; i + 1 < order.length; i++) {
        length += weightBetween(graph, order[i], order[i + 1]);
    }
    length += weightBetween(graph, order[order.length - 1], order[0]);
    return length;
}
