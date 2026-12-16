EXAM ?= exam-dull-java
LATEX = pdflatex

.PHONY: blank key clean

# Three passes: exam class needs the third to settle \numpoints on the cover page
blank: $(EXAM).tex
	$(LATEX) $(EXAM).tex
	$(LATEX) $(EXAM).tex
	$(LATEX) $(EXAM).tex

key: $(EXAM).tex
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"

# Build both variants
all: blank key

clean:
	rm -f *.aux *.log *.out *.pdf
