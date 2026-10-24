// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The suggestion box of a +: the files the server lists, the latest first, filtered as one types, and last "browse local files".
// Needs opened-history.js loaded first; fills #suggestion-box from #suggestion-template, both in index.html.

// What the one box of the page shows now: every + opens the same box, with its own kind and handlers.
var suggestionBox = { kind: "graphs", handlers: null, suggestions: [] };

// `suggestions` ranked: those opened in this browser first, the most recent first; then the others, newest file first.
function rankSuggestions(suggestions, kind) {
    return suggestions.slice().sort(function (first, second) {
        var opened = openedTime(kind, second.name) - openedTime(kind, first.name);
        return opened !== 0 ? opened : second.modified - first.modified;
    });
}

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

// Lists the suggestions whose name holds the filter's text, in rank order, then "browse local files".
function fillSuggestionList() {
    var box = document.getElementById("suggestion-box");
    var filter = box.querySelector(".suggestion-filter").value.trim().toLowerCase();
    var list = box.querySelector(".suggestion-list");
    list.replaceChildren();
    suggestionBox.suggestions.filter(function (suggestion) {
        return suggestion.name.toLowerCase().includes(filter);
    }).forEach(function (suggestion) {
        var opened = openedTime(suggestionBox.kind, suggestion.name);
        var when = opened > 0 ? "opened " + shortTime(opened) : "written " + shortTime(suggestion.modified);
        list.appendChild(makeSuggestionEntry(suggestion.name, when, function () { suggestionBox.handlers.choose(suggestion); }));
    });
    var browse = makeSuggestionEntry("browse local files", "", function () { suggestionBox.handlers.browseLocalFiles(); });
    browse.classList.add("browse-local-files");
    list.appendChild(browse);
}

// Opens the box under `button` for `kind`, "graphs" or "tours", with `handlers` {choose(suggestion), browseLocalFiles()}.
// The list comes from the server's /list/<kind>; while it comes, or when it cannot, only "browse local files".
function openSuggestionBox(button, kind, handlers) {
    var box = document.getElementById("suggestion-box");
    var place = button.getBoundingClientRect();
    suggestionBox.kind = kind;
    suggestionBox.handlers = handlers;
    suggestionBox.suggestions = [];
    box.setAttribute("aria-label", kind === "graphs" ? "add instances" : "add tours");
    box.querySelector(".suggestion-filter").value = "";
    box.style.top = (place.bottom + 4) + "px";
    box.style.left = place.left + "px";
    box.showPopover();
    fillSuggestionList();
    box.querySelector(".suggestion-filter").focus();
    fetch("/list/" + kind).then(function (response) {
        return response.json();
    }).then(function (listed) {
        suggestionBox.suggestions = rankSuggestions(listed, kind);
        fillSuggestionList();
    }).catch(function () {
        // No list: "browse local files" stays, alone.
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
