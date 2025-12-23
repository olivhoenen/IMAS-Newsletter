This repository hosts sources from all IMAS Newsletters.

Simply run `make` to generate a pdf version from these MarkDown newsletter files (requires `pandoc`, `pdflatex` and ImageMagick's `convert` tool).

To contribute, edit the corresponding `src/<date>/IMAS-news-<date>.md` file. 

Images should be placed in the same folder as the `.md` file and referenced just by filename, no path necessary.

Images common to all newsletters should go to `src/common` and referenced with a relative path, like so: `![Some caption](../common/common_image.png)`.

For vector graphics, use only SVG files. They will be converted to PNG automatically.

- [Newsletter #10 (December 2025)](src/2025-11/IMAS-news-2025-11.md)
- [Newsletter #9 (April 2025)](src/2025-04/IMAS-news-2025-04.md)
- [Newsletter #8 (October 2024)](src/2024-10/IMAS-news-2024-10.md)
- [Newsletter #7 (April 2024)](src/2024-04/IMAS-news-2024-04.md)
- [Newsletter #6 (December 2023)](src/2023-12/IMAS-news-2023-12.md)
- [Newsletter #5 (August 2023)](src/2023-08/IMAS-news-2023-08.md)
- [Newsletter #4 (April 2023)](src/2023-04/IMAS-news-2023-04.md)
- [Newsletter #3 (December 2022)](src/2022-Q4/IMAS-news-2022-Q4.md)
- [Newsletter #2 (August 2022)](src/2022-Q2/IMAS-news-2022-Q2.md)
- [Newsletter #1 (April 2022)](src/2022-Q1/IMAS-news-2022-Q1.md)
