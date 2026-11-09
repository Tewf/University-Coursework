// Generated with Claude Code (Anthropic) on 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
// Opens the page's guide, a dialog written once in index.html, at the section the button that opened it names:
// the bar's "Guide", the empty page's link and each drawing's "?" all lead to the same text.
// Loaded before viewer.js, which calls wireGuide.

// Opens the guide, then shows the section whose id is `sectionId`, or its top when there is none.
function openGuide(sectionId) {
    var guide = document.getElementById("user-guide");
    if (!guide.open) {
        guide.showModal();
    }
    var section = sectionId ? document.getElementById(sectionId) : null;
    if (section) {
        section.scrollIntoView({ block: "start" });
    } else {
        guide.querySelector(".guide-body").scrollTop = 0;
    }
}

// Every .guide-open opens the guide at its data-guide-section, those of panels opened later too, since one listener
// on the page hears them all. The guide's x, Escape (the browser's) and a click outside it close it.
function wireGuide() {
    var guide = document.getElementById("user-guide");
    document.addEventListener("click", function (event) {
        var opener = event.target.closest(".guide-open");
        if (opener) {
            openGuide(opener.dataset.guideSection);
        }
    });
    guide.querySelector(".guide-close").addEventListener("click", function () { guide.close(); });
    // A click on the backdrop lands on the dialog itself, never on its content.
    guide.addEventListener("click", function (event) {
        if (event.target === guide) {
            guide.close();
        }
    });
}
