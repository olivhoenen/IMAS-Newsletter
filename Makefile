IMGS = $(patsubst img/src/%.svg,img/%.png,$(wildcard img/src/*.svg))
TARGETS = $(patsubst static/src/%.md,static/%.pdf,$(wildcard static/src/IMAS-news-*.md))

all: $(IMGS) $(TARGETS)

img/%.png: img/src/%.svg
	convert $< $@

static/%.pdf: static/src/%.md
	pandoc -V geometry:margin=1.5cm -f markdown -t pdf $< -o $@

clean:
	@rm -f static/src/*~ img/src/*~
	@rm -f static/*.pdf img/*.png
