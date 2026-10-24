// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
// The instance a tour belongs to, by its name: TSPsolver, given a folder, names a tour after its instance and its
// method, berlin52-trivial.tour; given a file, as that file. Read by the page, and by the server through page-scripts.js.

// The instance names to try for a tour named `name`, without its extension, in order: the name as it is, then
// without its last "-<part>", again until none is left: "berlin52-trivial" gives ["berlin52-trivial", "berlin52"],
// and a method of several words, "berlin52-held-karp", one try more for each.
function instanceNameCandidates(name) {
    var candidates = [name];
    for (var cut = name.lastIndexOf("-"); cut > 0; cut = name.lastIndexOf("-", cut - 1)) {
        candidates.push(name.slice(0, cut));
    }
    return candidates;
}
