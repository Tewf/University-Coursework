# One source, two reports: main.pdf (maximum flow) and main-lp.pdf (with the
# linear-program approach, main.tex read with \withlp set by main-lp.tex).
REPORTS = main.pdf main-lp.pdf

.PHONY: all clean

all: $(REPORTS)

# latexmk reruns pdflatex until every cross-reference has settled;
# -halt-on-error stops on the first real failure instead of burying it.
%.pdf: %.tex main.tex preamble.tex $(wildcard sections/*/*.tex)
	latexmk -pdf -halt-on-error -interaction=nonstopmode $<

clean:
	latexmk -C main.tex main-lp.tex
	rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk *.synctex.gz
