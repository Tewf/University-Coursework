// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// Places the cities of every graph from its weights alone, by classical multidimensional scaling: the file holds no coordinates.
// Needs reading/graph-weights.js loaded first. Torgerson, Psychometrika 17(4), 1952.

// The distance between every two cities: the weight where they are joined; where they are not,
// the shortest path through the graph (Floyd and Warshall), so a graph with gaps can be placed too.
// Cities that no path joins are put at twice the largest distance found.
function distanceMatrix(graph) {
    var count = graph.vertexCount;
    var distances = [];
    for (var row = 0; row < count; row++) {
        distances.push([]);
        for (var column = 0; column < count; column++) {
            var weight = weightBetween(graph, row, column);
            distances[row].push(weight === null ? Infinity : weight);
        }
    }
    var hasGaps = distances.some(function (row) { return row.some(function (distance) { return distance === Infinity; }); });
    for (var through = 0; hasGaps && through < count; through++) {
        for (var from = 0; from < count; from++) {
            for (var to = 0; to < count; to++) {
                distances[from][to] = Math.min(distances[from][to], distances[from][through] + distances[through][to]);
            }
        }
    }
    var largest = Math.max.apply(null, distances.map(function (row) {
        return Math.max.apply(null, row.filter(Number.isFinite));
    }));
    return distances.map(function (row) {
        return row.map(function (distance) { return Number.isFinite(distance) ? distance : 2 * largest; });
    });
}

// Power iteration on `matrix` + shift x I, from a fixed start so the same graph is always placed the same way:
// the eigenvector whose shifted eigenvalue is largest in size, and the eigenvalue of `matrix` itself,
// as the Rayleigh quotient, which keeps its sign. Converged when the direction stops turning, its sign aside.
function powerIteration(matrix, shift) {
    var count = matrix.length;
    var vector = matrix.map(function (row, i) { return 1 + (i * 7919 % 97) / 97; });
    var timesMatrix = function (input, extra) {
        return matrix.map(function (row, i) {
            return row.reduce(function (sum, entry, j) { return sum + entry * input[j]; }, extra * input[i]);
        });
    };
    for (var iteration = 0; iteration < 3000; iteration++) {
        var size = Math.sqrt(vector.reduce(function (sum, entry) { return sum + entry * entry; }, 0)) || 1;
        vector = vector.map(function (entry) { return entry / size; });
        var next = timesMatrix(vector, shift);
        var nextSize = Math.sqrt(next.reduce(function (sum, entry) { return sum + entry * entry; }, 0)) || 1;
        var alignment = Math.abs(next.reduce(function (sum, entry, i) { return sum + entry * vector[i]; }, 0)) / nextSize;
        vector = next.map(function (entry) { return entry / nextSize; });
        if (1 - alignment < 1e-14 * count) {
            break;
        }
    }
    var product = timesMatrix(vector, 0);
    return { vector: vector, value: product.reduce(function (sum, entry, i) { return sum + entry * vector[i]; }, 0) };
}

// The eigenvector of the symmetric `matrix` with the largest eigenvalue, and that eigenvalue. When weights
// are not plane distances, the eigenvalue largest in size can be negative; shifted by it, every eigenvalue
// is at least 0 and the largest positive one leads.
function leadingEigenvector(matrix) {
    var found = powerIteration(matrix, 0);
    return found.value >= 0 ? found : powerIteration(matrix, -found.value);
}

// Placements already computed, one per graph read: a panel redraws often, the placement never changes.
var placedCities = new WeakMap();

// How many dimensions the cities are placed in: the drawing is in 3D. Its first two are the plane's.
var placementDimensions = 3;

// The cities of `graph` placed in space from its weights, as [x, y, z], so that the distances between them
// come as close as three dimensions allow to the weights. Classical MDS:
//   D2 = the squared distances; B = -1/2 J D2 J, J = I - 1/n, which centres every row and column
//   the three leading eigenvectors of B, each scaled by the square root of its eigenvalue, give x, y and z
// An eigenvalue at or below 0 gives 0 on its axis: cities that the weights put in a plane stay in a plane.
function placeCities(graph) {
    if (placedCities.has(graph)) {
        return placedCities.get(graph);
    }
    var squared = distanceMatrix(graph).map(function (row) {
        return row.map(function (distance) { return distance * distance; });
    });
    var count = squared.length;
    var rowMeans = squared.map(function (row) { return row.reduce(function (sum, entry) { return sum + entry; }, 0) / count; });
    var mean = rowMeans.reduce(function (sum, entry) { return sum + entry; }, 0) / count;
    var remaining = squared.map(function (row, i) {
        return row.map(function (entry, j) { return -0.5 * (entry - rowMeans[i] - rowMeans[j] + mean); });
    });
    var placed = squared.map(function () { return []; });
    for (var axis = 0; axis < placementDimensions; axis++) {
        var leading = leadingEigenvector(remaining);
        placed.forEach(function (point, i) { point.push(leading.vector[i] * Math.sqrt(Math.max(leading.value, 0))); });
        // Deflation: this direction taken out, the power iteration finds the next.
        remaining = remaining.map(function (row, i) {
            return row.map(function (entry, j) { return entry - leading.value * leading.vector[i] * leading.vector[j]; });
        });
    }
    placedCities.set(graph, placed);
    return placed;
}
