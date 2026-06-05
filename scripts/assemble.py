#!/usr/bin/env python3
"""
Assemble an IMAS newsletter from draft contributions and GitHub release notes.

Draft contributions live in drafts/<YYYY-MM>/<slug>/entry.md.
Within each section, contributions are assembled in alphabetical slug order.

Usage:
    # Default (HTML / MkDocs blog post → docs/newsletters/):
    python scripts/assemble.py --issue 11 --date 2026-06 --since 2025-12-01
    python scripts/assemble.py --issue 11 --date 2026-06 --releases /tmp/releases.md
    python scripts/assemble.py --issue 11 --date 2026-06 --no-releases

    # Legacy PDF format (pandoc + LaTeX → src/<date>/):
    python scripts/assemble.py --issue 11 --date 2026-06 --format pdf --no-releases
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
DRAFTS_DIR = REPO_ROOT / 'drafts'
SRC_DIR = REPO_ROOT / 'src'
DOCS_NEWSLETTERS_DIR = REPO_ROOT / 'docs' / 'newsletters'
SCRIPTS_DIR = Path(__file__).parent
PARTIALS_DIR = SCRIPTS_DIR / 'partials'

IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.gif', '.svg', '.pdf'}

SECTIONS = ['intro', 'ongoing_developments', 'sdcc_news', 'events']
SECTION_HEADINGS = {
    'intro': 'Introduction',
    'ongoing_developments': 'Ongoing developments',
    'sdcc_news': 'SDCC news',
    'events': 'Events and opportunities',
}


def parse_front_matter(text):
    """Return (metadata_dict, body_str) from a Markdown file with YAML front matter."""
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', text, re.DOTALL)
    if not m:
        return {}, text.strip()
    try:
        import yaml
        meta = yaml.safe_load(m.group(1)) or {}
    except ImportError:
        meta = {}
        for line in m.group(1).splitlines():
            if ':' in line:
                k, _, v = line.partition(':')
                meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


def load_drafts(issue_date):
    """Load contributions from drafts/<issue_date>/*/entry.md, sorted by slug."""
    issue_dir = DRAFTS_DIR / issue_date
    by_section = {s: [] for s in SECTIONS}

    if not issue_dir.exists():
        print(f'Warning: no drafts directory at {issue_dir}', file=sys.stderr)
        return by_section

    for entry_path in sorted(issue_dir.glob('*/entry.md')):
        text = entry_path.read_text()
        meta, body = parse_front_matter(text)
        section = meta.get('section', '').strip()
        if section not in SECTIONS:
            print(
                f'  Warning: {entry_path.parent.name}/entry.md has unknown '
                f'section "{section}", skipping. Valid: {", ".join(SECTIONS)}',
                file=sys.stderr,
            )
            continue
        by_section[section].append({'dir': entry_path.parent, 'meta': meta, 'body': body})
        print(f'  Loaded: {entry_path.parent.name} -> [{section}]', file=sys.stderr)

    return by_section


def fetch_releases_via_script(since, org, token, topics):
    """Invoke fetch_releases.py as a subprocess; return its stdout."""
    cmd = [sys.executable, str(SCRIPTS_DIR / 'fetch_releases.py'), '--since', since, '--org', org]
    if token:
        cmd += ['--token', token]
    if topics:
        cmd += ['--topics'] + topics
    result = subprocess.run(cmd, capture_output=True, text=True)
    sys.stderr.write(result.stderr)
    if result.returncode != 0:
        sys.exit(f'fetch_releases.py failed (exit {result.returncode}).')
    return result.stdout.strip()


def build_blog_front_matter(issue_number, date_str):
    """MkDocs Material blog post front matter (HTML output)."""
    try:
        dt = datetime.strptime(date_str, '%Y-%m')
        month_year = dt.strftime('%B %Y')
        iso_date = dt.strftime('%Y-%m-01')
    except ValueError:
        month_year = date_str
        iso_date = date_str
    slug = f'newsletter-{issue_number}'
    title = f'Newsletter #{issue_number} \u2014 {month_year}'
    return (
        f'---\n'
        f'date: {iso_date}\n'
        f'title: "{title}"\n'
        f'slug: {slug}\n'
        f'---\n'
    )


def build_front_matter(issue_number, date_str):
    try:
        month_year = datetime.strptime(date_str, '%Y-%m').strftime('%B %Y')
    except ValueError:
        month_year = date_str
    return (
        f'---\n'
        f'title: |\n'
        f'  ![IMAS](../common/IMAS-logo.png){{width=6cm}}  \n'
        f'  Newsletter #{issue_number}\n'
        f'date: {month_year}\n'
        f'output:\n'
        f'  pdf_document:\n'
        f'    latex_engine: pdflatex\n'
        f'header-includes:\n'
        f'  - \\usepackage{{tcolorbox}}\n'
        f'  - \\newtcolorbox{{myquote}}{{colback=lime!5!white, colframe=lime!75!black}}\n'
        f'  - \\renewenvironment{{quote}}{{\\begin{{myquote}}}}{{\\end{{myquote}}}}\n'
        f'  - \\usepackage{{hyperref}}\n'
        f'  - \\hypersetup{{colorlinks=true, pdfborderstyle={{/S/U/W 1}} }}\n'
        f'colorlinks: true\n'
        f'urlcolor: magenta\n'
        f'---\n'
    )


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument('--issue', required=True, type=int,
                        help='Newsletter issue number (e.g. 11)')
    parser.add_argument('--date', required=True, metavar='YYYY-MM',
                        help='Newsletter date matching the drafts subfolder (e.g. 2026-06)')

    rg = parser.add_mutually_exclusive_group()
    rg.add_argument('--since', metavar='YYYY-MM-DD',
                    help='Fetch GitHub releases on-the-fly since this date')
    rg.add_argument('--releases', metavar='FILE',
                    help='Path to a pre-fetched releases Markdown file (body only)')
    rg.add_argument('--no-releases', action='store_true',
                    help='Omit the releases section from the assembled newsletter')

    parser.add_argument('--token', default=os.environ.get('GITHUB_TOKEN'),
                        help='GitHub API token (or GITHUB_TOKEN env var)')
    parser.add_argument('--org', default='iterorganization',
                        help='GitHub org to scrape releases from (default: iterorganization)')
    parser.add_argument('--topics', nargs='+', default=['imas', 'fusion'], metavar='TOPIC',
                        help='Only include repos with ALL these topics (default: imas fusion)')
    parser.add_argument('--format', choices=['html', 'pdf'], default='html',
                        help='Output format: html (MkDocs blog post, default) or pdf (pandoc/LaTeX)')
    parser.add_argument('--output', '-o', default=None, metavar='FILE',
                        help='Output file (defaults: html → docs/newsletters/YYYY-MM-DD-newsletter-N.md, '
                             'pdf → src/<date>/IMAS-news-<date>.md)')
    args = parser.parse_args()

    fmt = args.format

    if args.output:
        out_path = Path(args.output)
    elif fmt == 'html':
        try:
            iso_prefix = datetime.strptime(args.date, '%Y-%m').strftime('%Y-%m-01')
        except ValueError:
            iso_prefix = args.date
        slug = f'newsletter-{args.issue}'
        out_path = DOCS_NEWSLETTERS_DIR / f'{iso_prefix}-{slug}.md'
    else:
        out_path = SRC_DIR / args.date / f'IMAS-news-{args.date}.md'

    # Load manual drafts
    print(f'Loading drafts from drafts/{args.date}/ ...', file=sys.stderr)
    drafts = load_drafts(args.date)

    # Obtain releases body (no top-level heading — assemble.py adds it)
    releases_body = ''
    if not args.no_releases:
        if args.releases:
            releases_body = Path(args.releases).read_text().strip()
        elif args.since:
            print('Fetching releases from GitHub...', file=sys.stderr)
            releases_body = fetch_releases_via_script(args.since, args.org, args.token, args.topics)
        else:
            print(
                'Warning: no releases source specified. '
                'Use --since, --releases, or --no-releases.',
                file=sys.stderr,
            )

    # Read "Staying in touch" from the tracked partial
    staying_path = PARTIALS_DIR / 'staying_in_touch.md'
    staying_text = staying_path.read_text().strip() if staying_path.exists() else ''

    # Assemble newsletter
    if fmt == 'html':
        parts = [build_blog_front_matter(args.issue, args.date)]
    else:
        parts = [build_front_matter(args.issue, args.date)]

    for section in SECTIONS:
        heading = SECTION_HEADINGS[section]
        parts.append(f'\n# {heading}\n')
        section_drafts = drafts[section]
        if section_drafts:
            for d in section_drafts:
                parts.append(d['body'] + '\n')
        else:
            parts.append(f'_TODO: Add content for this section._\n')

        # Releases section immediately follows Introduction
        if section == 'intro' and releases_body:
            if fmt == 'html':
                parts.append('\n<!-- more -->\n')
            parts.append('\n# Latest IMAS software releases\n')
            parts.append(releases_body + '\n')

    if staying_text:
        parts.append('\n# Staying in touch\n')
        parts.append(staying_text + '\n')

    content = '\n'.join(parts)

    # Write assembled newsletter
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content)
    print(f'Written: {out_path}', file=sys.stderr)

    # Copy images from draft contribution directories to the newsletter folder
    issue_dir = DRAFTS_DIR / args.date
    copied = 0
    if issue_dir.exists():
        for img in issue_dir.glob('*/*'):
            if img.suffix.lower() in IMAGE_EXTS:
                dest = out_path.parent / img.name
                shutil.copy2(img, dest)
                copied += 1
    if copied:
        print(f'Copied {copied} image(s) to {out_path.parent}/', file=sys.stderr)

    print(
        f'\nDone. '
        + (f'Commit docs/newsletters/ and push to gh/main to publish.'
           if fmt == 'html'
           else f'Run `make {out_path.with_suffix(".pdf")}` to build the PDF.'),
        file=sys.stderr,
    )


if __name__ == '__main__':
    main()
