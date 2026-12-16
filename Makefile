# Root Makefile — builds the master grading key (in master-key/).
# Per-variant builds live in exams/<slug>/Makefile.
#
# Usage:
#   make master-key                    # all variants
#   make master-key VARIANTS="01-dull-java 04-icelandic"
#   make clean

LATEX    = pdflatex
PYTHON   = python3
VARIANTS ?=
KEYDIR   = master-key

.PHONY: master-key master-key-data clean

master-key: master-key-data
	cd $(KEYDIR) && $(LATEX) master-key.tex
	cd $(KEYDIR) && $(LATEX) master-key.tex

master-key-data:
	$(PYTHON) $(KEYDIR)/build-master-key.py $(VARIANTS)

clean:
	rm -f $(KEYDIR)/master-key.aux $(KEYDIR)/master-key.log $(KEYDIR)/master-key.out $(KEYDIR)/master-key.pdf $(KEYDIR)/master-key-data.tex
