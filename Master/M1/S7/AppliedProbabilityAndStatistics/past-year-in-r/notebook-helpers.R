# What every explained notebook of the R labs needs. Each notebook starts with
#
#     source("../../notebook-helpers.R")
#     rmd <- read_rmd("../solution/<Lab>.Rmd")
#
# and then shows the solution's code chunks and prose from that file, and runs
# the chunks in the kernel, so the notebook never holds a second copy of the
# code. A chunk is named by a line it holds, `show_chunk(rmd, "lambda <- mean")`,
# since the handouts' chunks carry no labels; the first chunk holding the text
# is the one meant.

library(IRdisplay)

# The R Markdown file as its lines, plus the code chunks found in it: for each
# chunk, its header line, and the lines of code between the fences.
read_rmd <- function(path) {
    lines <- readLines(path, warn = FALSE)
    opens <- grep("^``` ?\\{r", lines)  # the handouts write both ```{r} and ``` {r}
    chunks <- lapply(opens, function(open) {
        close <- open + which(lines[(open + 1):length(lines)] == "```")[1]
        list(header = lines[open], code = lines[(open + 1):(close - 1)], open = open, close = close)
    })
    list(path = path, lines = lines, chunks = chunks)
}

# The first chunk of `rmd` holding `marker` in its code; an error names the
# marker when no chunk holds it, so a typo does not run the wrong chunk.
chunk <- function(rmd, marker) {
    found <- Filter(function(each) any(grepl(marker, each$code, fixed = TRUE)), rmd$chunks)
    if (length(found) == 0) stop("no chunk holds: ", marker)
    found[[1]]
}

# Display the code of the chunk holding `marker`, highlighted as R.
show_chunk <- function(rmd, marker) {
    display_markdown(paste0("```r\n", paste(chunk(rmd, marker)$code, collapse = "\n"), "\n```"))
}

# The state of R's random generator as the last chunk left it. The Jupyter R
# kernel draws from the generator between two cells (for its message ids), so
# a seeded sequence split across cells would drift from the knitted document's
# by one draw; run_chunk restores this state before a chunk and saves it after,
# and the chunks then see exactly the stream the knit saw.
generator <- new.env()

# Run the chunk holding `marker` in the notebook's global environment, so the
# objects it defines stay for the next cells, as they would in the knitted
# document. Its printed output and plots appear under the cell.
run_chunk <- function(rmd, marker) {
    if (exists("state", envir = generator)) {
        assign(".Random.seed", get("state", envir = generator), envir = globalenv())
    }
    code <- paste(chunk(rmd, marker)$code, collapse = "\n")
    for (expression in parse(text = code)) {
        result <- withVisible(eval(expression, envir = globalenv()))
        if (result$visible) print(result$value)
    }
    if (exists(".Random.seed", envir = globalenv())) {
        assign("state", get(".Random.seed", envir = globalenv()), envir = generator)
    }
    invisible(NULL)
}

# Display the prose of the .Rmd from the first line holding `first` up to,
# not including, the first line after it holding `last` (to the end when
# `last` is empty), rendered as markdown: the written answers of the
# solution, where a question is answered in words or in a derivation rather
# than in code. `last = "```"` stops at the next code chunk.
show_rmd <- function(rmd, first, last = "") {
    start <- grep(first, rmd$lines, fixed = TRUE)[1]
    end <- length(rmd$lines)
    if (nzchar(last)) {
        after <- grep(last, rmd$lines[(start + 1):length(rmd$lines)], fixed = TRUE)
        if (length(after) > 0) end <- start + after[1] - 1
    }
    display_markdown(paste(rmd$lines[start:end], collapse = "\n"))
}
