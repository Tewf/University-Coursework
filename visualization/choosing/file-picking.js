// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// The page's + buttons: the latest files suggested first when the page is served, the local files otherwise,
// and every file chosen handed on as text, in the order chosen.
// Needs opened-history.js, suggestion-box.js and reading/translation-request.js (pageIsServed) loaded first.

// Hands one chosen file, `text` named `fileName`, to chooser.use(text, fileName), and remembers it opened;
// a file `use` refuses, by throwing, goes to chooser.refuse(fileName, error, text).
function handOn(chooser, text, fileName) {
    try {
        chooser.use(text, fileName);
        rememberOpened(chooser.kind, fileName);
    } catch (error) {
        chooser.refuse(fileName, error, text);
    }
}

// The file a suggestion names, fetched from the page's own server, then handed on.
// A file the server no longer has is refused, like any file that cannot be read.
function chooseSuggestion(chooser, suggestion) {
    return fetch(suggestion.path).then(function (response) {
        if (!response.ok) {
            throw new Error("the server no longer has it");
        }
        return response.text();
    }).then(function (text) {
        handOn(chooser, text, suggestion.name);
    }).catch(function (error) {
        chooser.refuse(suggestion.name, error, "");
    });
}

// Wires the + `button` and its hidden file `input` to choose files of `kind`, "graphs" or "tours":
//   served: the suggestion box first, its last entry the local files; a suggestion is loaded from the server
//   opened from a file: the local files at once
// Every file chosen goes through handOn, then whenDone(); the input is emptied, so a file can be chosen again.
function wireFileChooser(button, input, kind, use, refuse, whenDone) {
    var chooser = { kind: kind, use: use, refuse: refuse };
    input.addEventListener("change", function () {
        var reading = Promise.resolve();
        Array.from(input.files).forEach(function (file) {
            reading = reading.then(function () {
                return file.text();
            }).then(function (text) {
                handOn(chooser, text, file.name);
            }).catch(function (error) {
                refuse(file.name, error, "");
            });
        });
        reading.then(function () {
            input.value = "";
            whenDone();
        });
    });
    button.addEventListener("click", function () {
        if (!pageIsServed()) {
            input.click();
            return;
        }
        openSuggestionBox(button, kind, {
            browseLocalFiles: function () { input.click(); },
            choose: function (suggestion) { chooseSuggestion(chooser, suggestion).then(whenDone); }
        });
    });
}
