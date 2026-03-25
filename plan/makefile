LATEX = pdflatex
MAIN = plan

# Compile PDF
all: $(MAIN).pdf

$(MAIN).pdf: $(MAIN).tex
	$(LATEX) $(MAIN).tex

# Clean auxiliary files
clean:
	rm -f *.aux *.log *.out *.toc 

# Remove PDF as well
everyclean: clean
	rm -f $(MAIN).pdf

# Open PDF
open:
	xdg-open $(MAIN).pdf