// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// Reads the files picked in a file input as text, one by one, in the order picked.

// On each pick in `input`: calls use(text, fileName) for every file, then whenDone().
// A file `use` refuses, by throwing, goes to refuse(fileName, error, text) and the others still go through;
// text is "" when the file could not even be read.
// The input is emptied afterwards, so the same file can be picked again.
function whenFilesPicked(input, use, refuse, whenDone) {
    input.addEventListener("change", function () {
        var reading = Promise.resolve();
        Array.from(input.files).forEach(function (file) {
            reading = reading.then(function () {
                return file.text();
            }).then(function (text) {
                try {
                    use(text, file.name);
                } catch (error) {
                    refuse(file.name, error, text);
                }
            }).catch(function (error) {
                refuse(file.name, error, "");
            });
        });
        reading.then(function () {
            input.value = "";
            whenDone();
        });
    });
}
