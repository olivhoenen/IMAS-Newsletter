# Selects all markdown files to convert to pdf:
MD_INPUTS = $(filter-out src/common, $(wildcard src/*/*.md))
MD_TARGETS = $(patsubst %.md, %.pdf, $(MD_INPUTS))
# Selects all svg images to convert to png:
SVG_INPUTS = $(wildcard src/*/*.svg)
SVG_TARGETS = $(patsubst %.svg, %.png, $(SVG_INPUTS))

.PHONY: clean html serve

all: $(SVG_TARGETS) $(MD_TARGETS)

html:
	mkdocs build

serve:
	mkdocs serve

# Convert all svg images to png:
%.png: %.svg
	@echo Converting $<
	@magick $< $@

# Convert md to pdf; we need dirname to find the images:
%.pdf: %.md
	@echo Converting $<
	@d=$$(dirname $<); \
	pandoc -V geometry:margin=1.5cm -f markdown --resource-path=$$d -t pdf $< -o $@

clean:
	@rm -f $(MD_TARGETS)
	@rm -f $(SVG_TARGETS)
