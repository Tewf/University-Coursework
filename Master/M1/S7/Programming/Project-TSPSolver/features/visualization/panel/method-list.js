// Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// A panel's list of the solver's methods, every one at once: its name, its costs as formulas and for this instance, its
// state; a row that can run has its own "solve", a row that cannot is greyed, with why. Its idea is the row's tooltip.
// Needs reading/server-requests.js and panel/solving.js loaded first; the methods come from the server, the solver's
// own table, never a list here.

var superscriptDigits = "⁰¹²³⁴⁵⁶⁷⁸⁹";

// `count` for a person: as it is up to 99 999, then with two figures and a power of ten, "1.4 × 10¹⁸".
function countInWords(count) {
    if (count < 1e5) {
        return String(Math.round(count));
    }
    var power = Math.floor(Math.log10(count));
    var exponent = String(power).split("").map(function (digit) { return superscriptDigits[Number(digit)]; }).join("");
    return (count / Math.pow(10, power)).toFixed(1) + " × 10" + exponent;
}

// `seconds` for a person, in hours, minutes and seconds: "under 1 s", "42 s", "3 min 5 s", "2 h 13 min 5 s"; from
// 100 000 hours on, the hours as countInWords writes them, "2.9 × 10⁶ h".
function durationInWords(seconds) {
    if (seconds < 1) {
        return "under 1 s";
    }
    var hours = Math.floor(seconds / 3600);
    if (hours >= 1e5) {
        return countInWords(seconds / 3600) + " h";
    }
    var minutes = Math.floor((seconds % 3600) / 60);
    var parts = [];
    if (hours > 0) {
        parts.push(hours + " h");
    }
    if (hours > 0 || minutes > 0) {
        parts.push(minutes + " min");
    }
    parts.push(Math.floor(seconds % 60) + " s");
    return parts.join(" ");
}

// `bytes` for a person, in the decimal units, to two figures past the bytes themselves: "208 B", "8.4 MB", "920 PB".
function bytesInWords(bytes) {
    var units = ["B", "kB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB"];
    var power = Math.min(units.length - 1, Math.max(0, Math.floor(Math.log10(Math.max(bytes, 1)) / 3)));
    var value = bytes / Math.pow(1000, power);
    return (power === 0 ? String(Math.round(value)) : String(Number(value.toPrecision(2)))) + " " + units[power];
}

// Why `method` cannot run on this instance, in words, or "" when it can: written, and fitting this machine.
function methodReason(method) {
    var reasons = [];
    if (!method.written) {
        reasons.push("not written yet");
    }
    if (!method.fits) {
        reasons.push("too large: up to " + method.fitsUpTo + " cities");
    }
    return reasons.join("; ");
}

// Fills the row `row`, from #method-row-template, with `method` as described for this instance: its name and state,
// its formulas, then its time and memory here. The time is an estimate, its steps times one step timed on this
// machine by TSPmethods: the tooltip gives both, after the method's idea.
function fillMethodRow(row, method) {
    var reason = methodReason(method);
    var known = method.steps > 0;
    row.title = method.name + ": " + method.idea + (known ? "\nhere " + countInWords(method.steps) + " steps of "
        + (method.seconds / method.steps * 1e9).toFixed(1) + " ns, one step as timed on this machine" : "");
    row.querySelector(".method-name").textContent = method.name;
    row.querySelector(".method-state").textContent = reason === "" ? "suggested" : reason;
    row.querySelector(".method-formulas").textContent = "time " + method.time + ", memory " + method.memory;
    row.querySelector(".method-here").textContent = known
        ? "here " + (method.seconds < 1 ? "" : "about ") + durationInWords(method.seconds) + " and " + bytesInWords(method.bytes)
        : "here not known yet";
    row.classList.toggle("is-suggested", reason === "");
}

// Says under the list `text`, or the node `content`: why it is empty, or what stops it.
function showMethodsNote(panel, content) {
    var note = panel.element.querySelector(".methods-note");
    note.replaceChildren(content);
    note.hidden = false;
}

// What the list says from the file: solving needs the server; the command lines that do it by hand.
function serverNeededNote(panel) {
    var note = document.importNode(document.getElementById("server-needed-template").content.firstElementChild, true);
    var instance = panel.graph.translatedFrom || panel.graph.name + ".tsp";
    note.querySelector(".methods-command").textContent = "build/TSPmethods " + panel.graph.vertexCount;
    note.querySelector(".solve-command").textContent = "build/TSPsolver solution/TSP-instances/<folder>/" + instance + " out/tours/ -m <method>";
    return note;
}

// Builds the panel's list of methods, under its facts: served, one row per method the server lists, in its order,
// each that can run with its "solve"; from the file, a note saying the server is needed, with the command lines.
// Published on a static site, the section is left out.
function buildMethodList(panel) {
    var list = panel.element.querySelector(".method-list");
    if (pageIsStatic()) {
        panel.element.querySelector(".methods").remove();
        return;
    }
    if (!pageIsServed()) {
        showMethodsNote(panel, serverNeededNote(panel));
        return;
    }
    requestMethods(panel.graph.vertexCount, panel.graph.translatedFrom || panel.graph.name).then(function (described) {
        described.methods.forEach(function (method) {
            var row = document.importNode(document.getElementById("method-row-template").content.firstElementChild, true);
            fillMethodRow(row, method);
            if (described.outputFolder !== null && methodReason(method) === "") {
                wireSolveRow(panel, row, method.name, described.outputFolder);
            }
            list.appendChild(row);
        });
        if (described.outputFolder !== null) {
            showTourNaming(panel, described.outputFolder);
        } else {
            showMethodsNote(panel, "The server finds no .tsp for this instance, so it cannot solve it.");
        }
    }).catch(function (error) {
        showMethodsNote(panel, "The solver's methods could not be listed: " + error.message);
    });
}
