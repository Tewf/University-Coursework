// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Distances in a TSPLIB 95 instance, between two cities and along a closed tour, as the solver computes them.
// A port of solution/src/DistanceFunctions.cpp and Tour::length: same formulas, same integer rounding.

// EUC_2D, TSPLIB 95 section 2.1: the straight-line distance, rounded to the nearest integer.
function euclideanDistance(a, b) {
    var xDifference = a.x - b.x;
    var yDifference = a.y - b.y;
    return Math.round(Math.sqrt(xDifference * xDifference + yDifference * yDifference));
}

// A GEO coordinate, DDD.MM, in radians. The degrees are the integer part, not
// nint(): what reproduces the published optima of burma14 and ulysses16.
function geographicalToRadians(degreesAndMinutes) {
    var pi = 3.141592; // the spec's value, not Math.PI
    var degrees = Math.trunc(degreesAndMinutes);
    var minutes = degreesAndMinutes - degrees;
    return pi * (degrees + 5.0 * minutes / 3.0) / 180.0;
}

// GEO, section 2.4: kilometres on a sphere the size of the Earth. As in the
// file, x is the latitude and y the longitude.
function geographicalDistance(a, b) {
    var earthRadius = 6378.388; // kilometres, the spec's value
    var latitudeA = geographicalToRadians(a.x);
    var longitudeA = geographicalToRadians(a.y);
    var latitudeB = geographicalToRadians(b.x);
    var longitudeB = geographicalToRadians(b.y);
    // q1, q2, q3 are the spec's own names, kept so the two can be compared.
    var q1 = Math.cos(longitudeA - longitudeB);
    var q2 = Math.cos(latitudeA - latitudeB);
    var q3 = Math.cos(latitudeA + latitudeB);
    var angle = Math.acos(0.5 * ((1.0 + q1) * q2 - (1.0 - q1) * q3));
    return Math.trunc(earthRadius * angle + 1.0);
}

// ATT, section 2.5: the straight-line distance divided by sqrt(10), rounded up.
function pseudoEuclideanDistance(a, b) {
    var xDifference = a.x - b.x;
    var yDifference = a.y - b.y;
    var distance = Math.sqrt((xDifference * xDifference + yDifference * yDifference) / 10.0);
    var rounded = Math.round(distance);
    if (rounded < distance) {
        return rounded + 1;
    }
    return rounded;
}

// The function `weightType` names (EUC_2D, GEO, ATT); an Error otherwise.
function distanceFunctionForWeightType(weightType) {
    if (weightType === "EUC_2D") {
        return euclideanDistance;
    }
    if (weightType === "GEO") {
        return geographicalDistance;
    }
    if (weightType === "ATT") {
        return pseudoEuclideanDistance;
    }
    throw new Error("unsupported EDGE_WEIGHT_TYPE: " + weightType);
}

// The weight between two cities of `instance`, given by position from 0:
// read from the matrix when the file gives one, measured from the coordinates otherwise.
function weightBetween(instance, firstCity, secondCity) {
    if (instance.weights !== null) {
        return instance.weights[firstCity][secondCity];
    }
    var distance = distanceFunctionForWeightType(instance.weightType);
    return distance(instance.coordinates[firstCity], instance.coordinates[secondCity]);
}

// The length of the closed tour `order` on `instance`; 0 below two cities.
//   length = sum over i of weight(order[i], order[i+1]), plus weight(last, first)
function tourLength(instance, order) {
    if (order.length < 2) {
        return 0;
    }
    var length = 0;
    for (var i = 0; i + 1 < order.length; i++) {
        length += weightBetween(instance, order[i], order[i + 1]);
    }
    length += weightBetween(instance, order[order.length - 1], order[0]);
    return length;
}
