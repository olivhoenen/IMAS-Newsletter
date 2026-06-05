# Newsletter Drafts

This folder collects contributions for upcoming IMAS newsletters.
Each newsletter issue has its own subfolder: `drafts/<YYYY-MM>/`.

## How to contribute

1. **Create a folder** for your contribution inside the current issue folder:
   ```
   drafts/<YYYY-MM>/<your-topic>/
   ```
   Use a short, descriptive name for `<your-topic>` (e.g. `new-ida-backend` or `jet-results`).
   Contributions in the same section are assembled in alphabetical slug order, so prefix with a
   number if ordering matters (e.g. `01-intro-text`, `02-acknowledgements`).

2. **Create `entry.md`** inside that folder with a `section:` key in the front matter:

   ```markdown
   ---
   section: ongoing_developments
   ---

   # Title of Your Contribution

   Your content here…
   ```

3. **Add images** alongside `entry.md` in the same folder and reference them by filename only:

   ```markdown
   ![My caption](my-figure.png)
   ```

   For vector graphics, save as `.svg` but reference the corresponding `.png` — the build system
   converts SVGs to PNGs automatically. Both the `.svg` and the reference to `.png` should be
   committed.

4. **Open a pull request.**

## Valid `section` values

| Value                   | Newsletter heading              |
|-------------------------|---------------------------------|
| `intro`                 | Introduction                    |
| `ongoing_developments`  | Ongoing developments            |
| `sdcc_news`             | SDCC news                       |
| `events`                | Events and opportunities        |

The **Latest IMAS software releases** section is auto-generated from GitHub releases and should
not be contributed manually.

## Markdown notes

- Use `#` or `##` headings — they become sub-headings within the assembled newsletter section.
- Block quotes (`> text`) render as styled lime callout boxes in the PDF.
- Keep line lengths reasonable; the Markdown is read directly by people reviewing the PR.
