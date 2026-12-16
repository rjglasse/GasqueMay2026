SHEET ?= team-sheet
LATEX  = pdflatex

.PHONY: all clean

all: $(SHEET).pdf

$(SHEET).pdf: $(SHEET).tex
	$(LATEX) $(SHEET).tex

clean:
	rm -f *.aux *.log *.out *.pdf
