// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The list of open files at the top: one entry per instance, never two, and the order the panels follow.
// Needs instance-panel.js loaded first; fills .open-files-list from #open-file-template, both in index.html.

// The entries, in the order shown, which is the panels' order too:
// {key, element, panel (null until its graph is open), status, message}.
var openFiles = [];
// The panels of entries dismissed with their x, by key: the panel stays on the page, and the entry, chosen
// again, takes it back rather than opening a second one.
var panelsOfDismissedEntries = new Map();

// The entry of `key`, an instance's name, or null.
function findOpenFile(key) {
    return openFiles.find(function (entry) { return entry.key === key; }) || null;
}

// The entry of `key`, made at the end of the list the first time; `source`, the file it came from, shows under the pointer.
// A file chosen again finds its entry: the list never holds the same instance twice.
function openFileEntry(key, source) {
    var entry = findOpenFile(key);
    if (entry === null) {
        entry = { key: key, element: null, panel: panelsOfDismissedEntries.get(key) || null, status: "", message: "" };
        panelsOfDismissedEntries.delete(key);
        entry.element = document.getElementById("open-file-template").content.firstElementChild.cloneNode(true);
        entry.element.querySelector(".open-file-name").textContent = key;
        entry.element.querySelector(".open-file-button").addEventListener("click", function () { showOpenFile(entry); });
        var dismiss = entry.element.querySelector(".open-file-dismiss");
        dismiss.setAttribute("aria-label", "dismiss " + key);
        dismiss.title = "dismiss " + key + "; its panel, if open, stays";
        dismiss.addEventListener("click", function () { dismissOpenFile(entry); });
        openFiles.push(entry);
        document.querySelector(".open-files-list").appendChild(entry.element);
    }
    entry.element.querySelector(".open-file-button").title = source;
    return entry;
}

// Says on `entry` its short `status`, and `message` in full on the list's line, where the latest news is read.
function setOpenFileStatus(entry, status, message, isProblem) {
    entry.status = status;
    entry.message = message;
    entry.element.querySelector(".open-file-status").textContent = status;
    entry.element.classList.toggle("problem", isProblem);
    showOpenFilesMessage(message, isProblem);
}

// Writes `message` on the list's line.
function showOpenFilesMessage(message, isProblem) {
    var line = document.querySelector(".open-files-message");
    line.textContent = message;
    line.title = message;
    line.classList.toggle("problem", isProblem);
}

// Puts every open panel in #panels in the list's order, after the hint.
function placePanels() {
    var panels = document.getElementById("panels");
    openFiles.forEach(function (entry) {
        if (entry.panel !== null && entry.panel.element.isConnected) {
            panels.appendChild(entry.panel.element);
        }
    });
}

// Moves `entry` to `place`, from 0, in the list, and its panel with it: the list and the panels share one order.
// Says where it went on the list's line.
function moveOpenFile(entry, place) {
    var target = Math.max(0, Math.min(openFiles.length - 1, place));
    openFiles.splice(openFiles.indexOf(entry), 1);
    openFiles.splice(target, 0, entry);
    var list = document.querySelector(".open-files-list");
    openFiles.forEach(function (each) { list.appendChild(each.element); });
    placePanels();
    showOpenFilesMessage(entry.key + " moved to place " + (target + 1) + " of " + openFiles.length, false);
}

// Takes `entry` off the list. Its panel, if it has one, stays where it is: the panel has its own x.
function dismissOpenFile(entry) {
    openFiles.splice(openFiles.indexOf(entry), 1);
    entry.element.remove();
    if (entry.panel !== null) {
        panelsOfDismissedEntries.set(entry.key, entry.panel);
    }
    showOpenFilesMessage(entry.key + " dismissed from the list", false);
}

// The entry whose panel is `panelElement`, or null.
function openFileOfPanel(panelElement) {
    return openFiles.find(function (entry) { return entry.panel !== null && entry.panel.element === panelElement; }) || null;
}

// Opens `graph` in `entry`: its panel is made once; a graph already open keeps its panel, brought into view.
function openGraphInEntry(entry, graph) {
    if (entry.panel === null) {
        entry.panel = createInstancePanel(graph);
        document.getElementById("panels").appendChild(entry.panel.element);
        placePanels();
        return;
    }
    showOpenFile(entry);
}

// Brings the panel of `entry` into view, put back in its place first if its x closed it;
// an entry without a panel says its message again.
function showOpenFile(entry) {
    if (entry.panel === null) {
        showOpenFilesMessage(entry.key + ": " + entry.message, entry.element.classList.contains("problem"));
        return;
    }
    if (!entry.panel.element.isConnected) {
        document.getElementById("panels").appendChild(entry.panel.element);
        placePanels();
        entry.element.querySelector(".open-file-status").textContent = entry.status;
    }
    entry.panel.element.scrollIntoView({ block: "start" });
}

// A panel's x closes it: its entry stays, says so, and opens it again when chosen.
document.addEventListener("panel-closed", function (event) {
    var entry = openFileOfPanel(event.target);
    if (entry !== null) {
        entry.element.querySelector(".open-file-status").textContent = "closed";
    }
});
