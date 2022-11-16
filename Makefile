IMGS = $(patsubst img/src/%.svg,img/%.png,$(wildcard img/src/*.svg))
TARGETS = $(patsubst static/src/%.md,static/%.pdf,$(wildcard static/src/IMAS-news-*.md))

.PHONY: img_ln img_all clean

all: img_all $(TARGETS)

# process all images:
img_all: img_ln $(IMGS)

# Convert all svg images from img/src to img/*.png:
img/%.png: img/src/%.svg
	convert $< $@

# Link all static images from img/src to img:
img_ln:
	cd img; for p in src/*.{png,jpg}; do ln -sf $${p} $$(basename $${p}); done; cd - >/dev/null 

static/%.pdf: img_all static/src/%.md
	pandoc -V geometry:margin=1.5cm -f markdown -t pdf $< -o $@

clean:
	@rm -f static/src/*~ img/src/*~ img/*.{png,jpg}
	@rm -f static/*.pdf 
