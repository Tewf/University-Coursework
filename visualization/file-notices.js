// Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
// A notice in place of a panel, for a picked file the page cannot read as it is: what it is, what to do, or its translation as it happens.
// Needs reading/translation-request.js, choosing/opened-history.js and panel/instance-panel.js loaded first.

// A copy of the translation icon, the page-and-arrow drawn once in #translation-icon-template.
function makeTranslationIcon() {
    return document.getElementById("translation-icon-template").content.firstElementChild.cloneNode(true);
}

// A new notice for `fileName`, from #file-notice-template, saying `message`.
function makeFileNotice(fileName, message) {
    var notice = document.getElementById("file-notice-template").content.firstElementChild.cloneNode(true);
    notice.querySelector(".file-notice-name").textContent = fileName;
    notice.querySelector(".file-notice-message").textContent = message;
    return notice;
}

// Served: says the .tsp is being translated, asks the server, then says where the graph file now is
// and opens its panel right after the notice; or says why it could not be translated.
function translateIntoPanel(notice, text, fileName) {
    var message = notice.querySelector(".file-notice-message");
    notice.querySelector(".file-notice-icon").appendChild(makeTranslationIcon());
    notice.classList.add("is-translating");
    message.textContent = "translating " + fileName + " through TSPgraph";
    requestTranslation(text, fileName).then(function (translated) {
        message.textContent = "translated: the graph file is " + translated.path;
        rememberOpened("graphs", translated.path);
        notice.after(createInstancePanel(translated.graph).element);
    }).catch(function (error) {
        notice.classList.add("is-refused");
        message.textContent = "not translated: " + error.message;
    }).then(function () {
        notice.classList.remove("is-translating");
    });
}

// The notice for a picked file that `error` refused, `text` being its content:
//   not a graph file, a .tsp: translated here when the page is served, or how to translate it
//   not a graph file, anything else: "not supported format"
//   a graph file that does not fit the format: what is wrong with it
function fileNotice(fileName, error, text) {
    if (error.isNotAGraphFile !== true) {
        return makeFileNotice(fileName, "a graph file that does not fit the format: " + error.message + ".");
    }
    if (!/\.tsp$/i.test(fileName)) {
        return makeFileNotice(fileName, "not supported format");
    }
    var notice = makeFileNotice(fileName, "not a graph file yet: put it in visualization/graphs/ and run "
        + "node visualization/solver-bridge/translate-to-graphs.js");
    if (pageIsServed()) {
        translateIntoPanel(notice, text, fileName);
    } else {
        notice.querySelector(".file-notice-hint").textContent = "or open the page with "
            + "node visualization/solver-bridge/serve-page.js to translate it here";
    }
    return notice;
}
