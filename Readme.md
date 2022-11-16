This repository hosts sources from all IMAS Newsletters.

Simply run `make` to generate a pdf version from these MarkDown newsletter files (requires `pandoc`, `pdflatex` and ImageMagick's `convert` tool). 

To contribute, edit the corresponding `static/src/IMAS-news-*.md` file. 

Images should be placed in `img/src`. The md file should reference the images as 
`![Some caption](./img/image_filename.png)`. If you run `make img_all` it converts and links the images so that they are found both by the md editor and the Makefile. JPG and PNG images will be used as they are. SVG images will be converted to PNG. There is a soft link in `static/src/` to `img`. This allows both the md editor and the Makefile to find the images.


- [Newsletter #1 (April 2022)](static/src/IMAS-news-2022-Q1.md)
- ...
