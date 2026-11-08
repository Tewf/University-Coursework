MAIN = main

.PHONY: all clean

all: $(MAIN).pdf

# Sections 1 to 4 and the preamble are read from ../report/, so a change there
# rebuilds this report too.
$(MAIN).pdf: $(MAIN).tex ../report/preamble.tex $(wildcard ../report/sections/*/*.tex) $(wildcard sections/*/*.tex)
	latexmk -pdf -halt-on-error -interaction=nonstopmode $(MAIN).tex

clean:
	latexmk -C
	rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk *.synctex.gz
