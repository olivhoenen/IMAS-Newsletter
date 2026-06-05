#!/usr/bin/env python3
"""
Create a GitHub Release for each newsletter file newly added in this push.
Called by the deploy GitHub Actions workflow; requires GH_TOKEN env var.

A GitHub Release makes the repository's "Watch → Releases" notification
fire, so subscribers receive an email from GitHub automatically.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ZERO_SHA = '0' * 40


def run(cmd, **kwargs):
    return subprocess.run(cmd, capture_output=True, text=True, **kwargs)


def main():
    before = os.environ.get('BEFORE_SHA', ZERO_SHA)
    after = os.environ.get('AFTER_SHA', '')
    repo = os.environ.get('GITHUB_REPOSITORY', '')

    if not after:
        print('AFTER_SHA not set; skipping release creation.')
        return

    # Initial push has no parent commit — skip to avoid git errors
    if before == ZERO_SHA:
        print('Initial push detected; skipping release creation.')
        return

    # Find .md files that were added (not modified) in this push
    diff = run(['git', 'diff', '--diff-filter=A', '--name-only', before, after])
    if diff.returncode != 0:
        print(f'git diff failed: {diff.stderr}', file=sys.stderr)
        return

    new_files = [
        Path(f) for f in diff.stdout.splitlines()
        if f.startswith('docs/newsletters/') and f.endswith('.md')
    ]

    if not new_files:
        print('No new newsletters in this push.')
        return

    owner, _, name = repo.partition('/')
    site_url = f'https://{owner}.github.io/{name}/'

    for path in new_files:
        if not path.exists():
            print(f'File not found: {path}', file=sys.stderr)
            continue

        content = path.read_text()

        slug_m = re.search(r'^slug:\s*(.+)$', content, re.MULTILINE)
        slug = slug_m.group(1).strip() if slug_m else path.stem

        title_m = re.search(r'^title:\s*"?(.+?)"?\s*$', content, re.MULTILINE)
        title = title_m.group(1) if title_m else slug

        tag = slug   # e.g. "newsletter-11"
        url = f'{site_url}{slug}/'
        notes = f'**{title}** is now available.\n\n[Read online]({url})'

        # Idempotent: skip if the release tag already exists
        check = run(['gh', 'release', 'view', tag])
        if check.returncode == 0:
            print(f'Release "{tag}" already exists; skipping.')
            continue

        result = run([
            'gh', 'release', 'create', tag,
            '--title', title,
            '--notes', notes,
            '--latest',
        ])
        if result.returncode == 0:
            print(f'Created release: {tag} — {title}')
        else:
            print(f'Failed to create release "{tag}": {result.stderr}', file=sys.stderr)


if __name__ == '__main__':
    main()
