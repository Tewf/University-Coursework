// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Paints a graph's weights, its distance matrix, as a heat map on a canvas, one pixel per pair of cities, and reads out the pair under the pointer.
// Needs viewer-settings.js and graph-weights.js loaded first.

// The colour `fraction` of the way from `lowColour` to `highColour`, both "#rrggbb", as [red, green, blue].
function mixColours(lowColour, highColour, fraction) {
    var mixed = [];
    for (var channel = 0; channel < 3; channel++) {
        var low = parseInt(lowColour.substr(1 + 2 * channel, 2), 16);
        var high = parseInt(highColour.substr(1 + 2 * channel, 2), 16);
        mixed.push(Math.round(low + (high - low) * fraction));
    }
    return mixed;
}

// The largest weight of `graph`; 1 when every weight is 0, so a fraction of it never divides by zero.
function largestWeight(graph) {
    var largest = 0;
    graph.weights.forEach(function (row) {
        row.forEach(function (weight) { largest = weight === null ? largest : Math.max(largest, weight); });
    });
    return largest || 1;
}

// Paints `graph` into `canvas`: row i, column j is weight(i, j), from the matrixLow colour at 0 to
// matrixHigh at the largest weight, and matrixMissing where the graph does not join the two.
// `scale` gets the two ends in words; `readout` names the pair under the pointer, or says there is no edge.
function drawWeightMatrix(canvas, scale, readout, graph) {
    var count = graph.vertexCount;
    var largest = largestWeight(graph);
    var colours = viewerSettings.colours;
    canvas.width = count;
    canvas.height = count;
    var context = canvas.getContext("2d");
    var image = context.createImageData(count, count);
    for (var row = 0; row < count; row++) {
        for (var column = 0; column < count; column++) {
            var weight = weightBetween(graph, row, column);
            var colour = weight === null ? mixColours(colours.matrixMissing, colours.matrixMissing, 0)
                : mixColours(colours.matrixLow, colours.matrixHigh, weight / largest);
            image.data.set([colour[0], colour[1], colour[2], 255], 4 * (row * count + column));
        }
    }
    context.putImageData(image, 0, 0);
    scale.textContent = "Lightest: 0. Darkest: " + largest + ", the largest distance." + (graph.complete === false ? " Grey: no edge." : "");
    var idle = "Point at a cell to read its distance; rows and columns are cities, from 1.";
    readout.textContent = idle;
    canvas.addEventListener("mousemove", function (event) {
        var box = canvas.getBoundingClientRect();
        var column = Math.min(count - 1, Math.floor((event.clientX - box.left) / box.width * count));
        var row = Math.min(count - 1, Math.floor((event.clientY - box.top) / box.height * count));
        var weight = weightBetween(graph, row, column);
        readout.textContent = "Row " + (row + 1) + ", column " + (column + 1) + ": " + (weight === null ? "no edge." : "distance " + weight + ".");
    });
    canvas.addEventListener("mouseleave", function () {
        readout.textContent = idle;
    });
}
