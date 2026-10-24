// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The suggestion box of a +: the files the server lists, by their path and in its order, filtered as one types, and last "browse local files".
// Needs reading/server-requests.js loaded first; fills #suggestion-box from #suggestion-template, both in index.html.

// What the one box of the page shows now: every + opens the same box, with its own kind and handlers.
var suggestionBox = { kind: "graphs", handlers: null, suggestions: [], problem: "" };

// A time in words, short: "24/10/2026, 17:05" in the browser's own way of writing dates.
function shortTime(milliseconds) {
    return new Date(milliseconds).toLocaleString([], { dateStyle: "short", timeStyle: "short" });
}

// One entry of the list, from #suggestion-template: `name`, `when`, and what a click does; the box closes first.
function makeSuggestionEntry(name, when, onChoose) {
    var entry = document.getElementById("suggestion-template").content.firstElementChild.cloneNode(true);
    entry.querySelector(".suggestion-name").textContent = name;
    entry.querySelector(".suggestion-when").textContent = when;
    entry.querySelector("button").addEventListener("click", function () {
        document.getElementById("suggestion-box").hidePopover();
        onChoose();
    });
    return entry;
}

// Lists the suggestions whose path holds the filter's text, whatever its case, in the server's order, then "browse local files".
// A graph says when it was created; a tour when it was last opened, or else written.
function fillSuggestionList() {
    var box = document.getElementById("suggestion-box");
    var filter = box.querySelector(".suggestion-filter").value.trim().toLowerCase();
    var list = box.querySelector(".suggestion-list");
    list.replaceChildren();
    if (suggestionBox.problem !== "") {
        var said = document.createElement("li");
        said.className = "suggestion-problem problem";
        said.textContent = "No suggestions: " + suggestionBox.problem + ".";
        list.appendChild(said);
    }
    suggestionBox.suggestions.filter(function (suggestion) {
        return suggestion.name.toLowerCase().includes(filter);
    }).forEach(function (suggestion) {
        var when = suggestionBox.kind === "graphs" ? "created " + shortTime(suggestion.created)
            : (suggestion.accessed > 0 ? "opened " + shortTime(suggestion.accessed) : "written " + shortTime(suggestion.modified));
        list.appendChild(makeSuggestionEntry(suggestion.name, when, function () { suggestionBox.handlers.choose(suggestion); }));
    });
    var browse = makeSuggestionEntry("browse local files", "", function () { suggestionBox.handlers.browseLocalFiles(); });
    browse.classList.add("browse-local-files");
    list.appendChild(browse);
}

// Opens the box under `button` for `kind`, "graphs" or "tours", with `handlers` {choose(suggestion), browseLocalFiles()}.
// The list comes from the server: graphs the most recently created first, tours the most recently opened first.
// While it comes, or when it cannot, only "browse local files".
function openSuggestionBox(button, kind, handlers) {
    var box = document.getElementById("suggestion-box");
    var place = button.getBoundingClientRect();
    suggestionBox.kind = kind;
    suggestionBox.handlers = handlers;
    suggestionBox.suggestions = [];
    suggestionBox.problem = "";
    box.setAttribute("aria-label", kind === "graphs" ? "add instances" : "add tours");
    box.querySelector(".suggestion-filter").value = "";
    box.style.top = (place.bottom + 4) + "px";
    box.style.left = place.left + "px";
    box.showPopover();
    fillSuggestionList();
    box.querySelector(".suggestion-filter").focus();
    requestSuggestions(kind).then(function (listed) {
        suggestionBox.suggestions = listed;
        fillSuggestionList();
    }).catch(function (error) {
        // No list: why, in words, and "browse local files", alone.
        suggestionBox.problem = error.message;
        fillSuggestionList();
    });
}

// Typing filters the list; Enter chooses the first entry shown, the local files when nothing else matches.
document.querySelector("#suggestion-box .suggestion-filter").addEventListener("input", fillSuggestionList);
document.querySelector("#suggestion-box .suggestion-filter").addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
        event.preventDefault();
        document.querySelector("#suggestion-box .suggestion-list button").click();
    }
});
