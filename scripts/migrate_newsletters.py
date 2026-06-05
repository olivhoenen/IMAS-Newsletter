#!/usr/bin/env python3
"""
One-time migration: convert existing pandoc-format newsletters in src/ to
MkDocs blog posts in docs/newsletters/.

Run once from the repo root:
    python scripts/migrate_newsletters.py
"""

import re
import shutil
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
OUT_DIR = REPO_ROOT / 'docs' / 'newsletters'

# (src_folder, iso_date, issue_number)
NEWSLETTERS = [
    ('2022-Q1', '2022-04-01', 1),
    ('2022-Q2', '2022-08-01', 2),
    ('2022-Q4', '2022-12-01', 3),
    ('2023-04', '2023-04-01', 4),
    ('2023-08', '2023-08-01', 5),
    ('2023-12', '2023-12-01', 6),
    ('2024-04', '2024-04-01', 7),
    ('2024-10', '2024-10-01', 8),
    ('2025-04', '2025-04-01', 9),
    ('2025-11', '2025-12-01', 10),
]

IMAGE_EXTS = {'.png', '.jpg', '.jpeg', '.gif', '.svg'}

OUT_DIR.mkdir(parents=True, exist_ok=True)

for src_folder, iso_date, issue_num in NEWSLETTERS:
    src_dir = REPO_ROOT / 'src' / src_folder
    md_files = list(src_dir.glob('*.md'))
    if not md_files:
        print(f'WARNING: no .md in {src_dir}, skipping.')
        continue
    src_md = md_files[0]

    raw = src_md.read_text()

    # Strip YAML front matter (everything between the first two --- delimiters)
    body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', raw, flags=re.DOTALL).strip()

    dt = datetime.strptime(iso_date, '%Y-%m-%d')
    month_year = dt.strftime('%B %Y')
    slug = f'newsletter-{issue_num}'
    title = f'Newsletter #{issue_num} \u2014 {month_year}'

    # Insert <!-- more --> between the first and second top-level (# ) heading
    lines = body.split('\n')
    h1_count = 0
    insert_at = None
    for i, line in enumerate(lines):
        if re.match(r'^# [^#]', line):
            h1_count += 1
            if h1_count == 2:
                insert_at = i
                break

    if insert_at is not None:
        lines = lines[:insert_at] + ['', '<!-- more -->', ''] + lines[insert_at:]
    else:
        print(f'  Note: could not find second # heading in newsletter #{issue_num}; no excerpt marker added.')

    body = '\n'.join(lines)

    front_matter = (
        f'---\n'
        f'date: {iso_date}\n'
        f'title: "{title}"\n'
        f'slug: {slug}\n'
        f'---\n\n'
    )

    out_file = OUT_DIR / f'{iso_date}-{slug}.md'
    out_file.write_text(front_matter + body)
    print(f'Wrote {out_file.name}')

    # Copy images (flat — image filenames must be unique across all newsletters)
    copied = 0
    for img in src_dir.iterdir():
        if img.suffix.lower() in IMAGE_EXTS:
            shutil.copy2(img, OUT_DIR / img.name)
            copied += 1
    if copied:
        print(f'  Copied {copied} image(s)')

print('Done.')
