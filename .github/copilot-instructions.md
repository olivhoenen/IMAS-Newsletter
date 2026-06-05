# IMAS Newsletter — Copilot Instructions

## HTML site (primary)

The newsletter is published as a GitHub Pages site built with MkDocs + Material theme.

```bash
# Install site dependencies (once)
pip install -r requirements.txt

# Build site locally
make html          # → site/

# Live preview
make serve         # http://localhost:8000
```

GitHub Pages deployment happens automatically via `.github/workflows/deploy.yml` on every push to `gh/main`. The workflow also creates a GitHub Release (notifying repository watchers) when a new file is added to `docs/newsletters/`.

GitHub Pages must be configured to use **GitHub Actions** as the source (Settings → Pages → Source).

### Newsletter posts

Each newsletter is a blog post in `docs/newsletters/YYYY-MM-DD-newsletter-N.md` with:
```yaml
---
date: 2025-12-01
title: "Newsletter #10 — December 2025"
slug: newsletter-10
authors:
  - imas-team
---
```
The `<!-- more -->` separator marks the excerpt boundary (everything before it appears on the home page listing).

## Content-gathering workflow

New newsletters are assembled from two sources:
1. **Manual contributions** — PRs into `drafts/<YYYY-MM>/<slug>/entry.md`
2. **Auto-scraped GitHub releases** — repos in `iterorganization` with `imas` **and** `fusion` topics

```bash
# Install script dependencies (once)
pip install -r scripts/requirements.txt

# 1. Pre-fetch releases and review (requires GITHUB_TOKEN)
python scripts/fetch_releases.py --since 2025-12-01 -o /tmp/releases.md

# 2. Assemble (default: HTML blog post → docs/newsletters/)
python scripts/assemble.py --issue 11 --date 2026-06 --releases /tmp/releases.md

# 3. Commit docs/newsletters/ and push to gh/main to publish
git add docs/newsletters/ && git commit -m "Publish newsletter #11" && git push gh main
```

Set `GITHUB_TOKEN` (or pass `--token`) when fetching releases — unauthenticated requests are limited to 60/hour.

### Draft contributions

Contributors create `drafts/<YYYY-MM>/<slug>/entry.md` with a `section:` front matter key and open a PR. Valid sections: `intro`, `ongoing_developments`, `sdcc_news`, `events`. See `drafts/README.md` for contributor instructions.

## Repository layout

```
docs/
  index.md                         # site home page (intro + subscribe instructions)
  .authors.yml                     # blog author profiles
  assets/IMAS-logo.svg             # shared logo
  newsletters/YYYY-MM-DD-*.md      # newsletter blog posts + their images (flat)
drafts/<YYYY-MM>/<slug>/entry.md   # pending contributions (one dir per contribution)
scripts/
  assemble.py                      # assemble newsletter from drafts + releases
  fetch_releases.py                # scrape GitHub releases
  notify_release.py                # create GitHub Release (called by deploy workflow)
  partials/staying_in_touch.md     # reusable "Staying in touch" section
src/<YYYY-MM>/                     # historical newsletters in pandoc/PDF format
template.md                        # pandoc/PDF newsletter template (legacy)
mkdocs.yml                         # MkDocs site configuration
requirements.txt                   # MkDocs site dependencies
scripts/requirements.txt           # assembly script dependencies
```

## Conventions

- Newsletter blog posts use `slug: newsletter-N` which determines the URL (`/newsletter-N/`).
- The `<!-- more -->` separator goes after the Introduction section; the deploy workflow fails with `--strict` if posts lack it.
- Images go flat in `docs/newsletters/` alongside the post; filenames must be unique across all issues.
- Block quotes (`> text`) render as admonition-style boxes via the Material theme.
- The `attr_list` Markdown extension is enabled, so `![cap](img.png){width=400px}` works.

## Legacy PDF build

Old newsletters in `src/` can still be built to PDF (requires `pandoc`, `pdflatex`, ImageMagick):
```bash
make src/2025-11/IMAS-news-2025-11.pdf
make clean
```
