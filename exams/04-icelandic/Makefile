EXAM ?= exam-icelandic
LATEX = pdflatex

.PHONY: blank key all clean

blank: $(EXAM).tex
	$(LATEX) $(EXAM).tex
	$(LATEX) $(EXAM).tex
	$(LATEX) $(EXAM).tex

key: $(EXAM).tex
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"
	$(LATEX) -jobname=$(EXAM)-key "\def\showanswers{1}\input{$(EXAM)}"

all: blank key

clean:
	rm -f *.aux *.log *.out *.pdf
