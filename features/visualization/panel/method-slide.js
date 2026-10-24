// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// A panel's slide of the solver's methods: one card at a time, each with its idea, its costs as formulas and for this
// instance, whether it fits this machine and whether it is written; the first suggested card shown first.
// Needs reading/server-requests.js and panel/solving.js loaded first; the methods come from the server, the solver's own
// table, never a list here; each card served solves with its method, through solving.js.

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

// `bytes` for a person, in the decimal units, to two figures past the bytes themselves: "208 B", "8.4 MB", "920 PB".
function bytesInWords(bytes) {
    var units = ["B", "kB", "MB", "GB", "TB", "PB", "EB", "ZB", "YB"];
    var power = Math.min(units.length - 1, Math.max(0, Math.floor(Math.log10(Math.max(bytes, 1)) / 3)));
    var value = bytes / Math.pow(1000, power);
    return (power === 0 ? String(Math.round(value)) : String(Number(value.toPrecision(2)))) + " " + units[power];
}

// Why `method` is not suggested for this instance, in words, or "" when it is: written, and fitting this machine.
function methodReason(method) {
    var reasons = [];
    if (!method.written) {
        reasons.push("not written yet");
    }
    if (!method.fits) {
        reasons.push("too large for this machine: up to " + method.fitsUpTo + " cities");
    }
    return reasons.join("; ");
}

// Fills the card `card`, from #method-card-template, with `method` as described for this instance: its formulas,
// then its counts here. The expected time is a count of steps only: no seconds without a measured rate.
function fillMethodCard(card, method) {
    var reason = methodReason(method);
    card.querySelector(".method-name").textContent = method.name;
    card.querySelector(".method-state").textContent = reason === "" ? "suggested" : reason;
    card.querySelector(".method-idea").textContent = method.idea;
    card.querySelector(".method-time").textContent = method.time;
    card.querySelector(".method-memory").textContent = method.memory;
    card.querySelector(".method-steps").textContent = method.steps > 0 ? countInWords(method.steps) + " steps, not measured yet" : "not known yet";
    card.querySelector(".method-bytes").textContent = method.bytes > 0 ? bytesInWords(method.bytes) : "not known yet";
    card.querySelector(".method-fits").textContent = method.fits ? "fits" : "too large: up to " + method.fitsUpTo + " cities";
    card.querySelector(".method-written").textContent = method.written ? "yes" : "not yet";
    card.classList.toggle("is-suggested", reason === "");
}

// Shows card `index` of the panel's slide, and its dot as the current one.
function showMethodCard(panel, index) {
    var slide = panel.element.querySelector(".method-slide");
    var cards = slide.querySelectorAll(".method-card");
    panel.methodCard = (index + cards.length) % cards.length;
    cards.forEach(function (card, position) { card.hidden = position !== panel.methodCard; });
    slide.querySelectorAll(".slide-dot").forEach(function (dot, position) {
        dot.setAttribute("aria-current", position === panel.methodCard ? "true" : "false");
    });
}

// The card that says, from the file, that solving needs the server, and the command lines that do it by hand.
function serverNeededCard(panel) {
    var card = document.importNode(document.getElementById("server-needed-template").content.firstElementChild, true);
    var instance = panel.graph.translatedFrom || panel.graph.name + ".tsp";
    card.querySelector(".methods-command").textContent = "build/TSPmethods " + panel.graph.vertexCount;
    card.querySelector(".solve-command").textContent = "build/TSPsolver solution/TSP-instances/<folder>/" + instance + " out/tours/ -m <method>";
    return card;
}

// Builds the panel's slide, under its facts: served, one card per method the server lists, on the first suggested;
// from the file, one card saying the server is needed, with the command lines instead.
function buildMethodSlide(panel) {
    var slide = panel.element.querySelector(".method-slide");
    var cards = slide.querySelector(".method-cards");
    var dots = slide.querySelector(".slide-dots");
    var show = function (methods, folder) {
        cards.replaceChildren();
        dots.replaceChildren();
        methods.forEach(function (method) {
            var card = document.importNode(document.getElementById("method-card-template").content.firstElementChild, true);
            fillMethodCard(card, method);
            if (folder !== null) {
                wireSolveCard(panel, card, method.name, folder);
            } else {
                card.querySelector(".method-unsolvable").hidden = false;
            }
            cards.appendChild(card);
            var dot = document.createElement("button");
            dot.type = "button";
            dot.className = "slide-dot";
            dot.setAttribute("aria-label", method.name);
            dot.title = method.name;
            dot.addEventListener("click", function () { showMethodCard(panel, methods.indexOf(method)); });
            dots.appendChild(dot);
        });
        var suggested = methods.findIndex(function (method) { return methodReason(method) === ""; });
        showMethodCard(panel, Math.max(0, suggested));
    };
    slide.querySelector(".slide-previous").addEventListener("click", function () { showMethodCard(panel, panel.methodCard - 1); });
    slide.querySelector(".slide-next").addEventListener("click", function () { showMethodCard(panel, panel.methodCard + 1); });
    slide.addEventListener("keydown", function (event) {
        if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
            showMethodCard(panel, panel.methodCard + (event.key === "ArrowLeft" ? -1 : 1));
            event.preventDefault();
        }
    });
    if (!pageIsServed()) {
        cards.replaceChildren(serverNeededCard(panel));
        slide.classList.add("is-alone");
        return;
    }
    requestMethods(panel.graph.vertexCount, panel.graph.translatedFrom || panel.graph.name).then(function (described) {
        panel.methods = described;
        show(described.methods, described.outputFolder);
    }).catch(function (error) {
        cards.textContent = "The solver's methods could not be listed: " + error.message + ".";
        slide.classList.add("is-alone");
    });
}
