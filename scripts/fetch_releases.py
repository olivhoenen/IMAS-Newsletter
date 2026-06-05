#!/usr/bin/env python3
"""
Fetch GitHub releases from an organization since a given date and format
them as Markdown (body only, no top-level heading) for the IMAS newsletter.

Usage:
    python scripts/fetch_releases.py --since 2025-12-01
    python scripts/fetch_releases.py --since 2025-12-01 --output releases.md
    GITHUB_TOKEN=ghp_... python scripts/fetch_releases.py --since 2025-12-01
"""

import argparse
import os
import sys
from datetime import datetime, timezone

try:
    import requests

    def _get(url, token=None):
        headers = {
            'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2022-11-28',
        }
        if token:
            headers['Authorization'] = f'Bearer {token}'
        r = requests.get(url, headers=headers, timeout=30)
        if r.status_code == 403:
            reset = r.headers.get('X-RateLimit-Reset', 'unknown')
            sys.exit(
                f'GitHub API rate limit exceeded (HTTP 403). '
                f'Rate limit resets at Unix time {reset}. '
                f'Set GITHUB_TOKEN to increase limits.'
            )
        r.raise_for_status()
        return r.json(), r.headers

except ImportError:
    import json
    from urllib.request import Request, urlopen
    from urllib.error import HTTPError

    def _get(url, token=None):
        headers = {
            'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2022-11-28',
        }
        if token:
            headers['Authorization'] = f'Bearer {token}'
        req = Request(url, headers=headers)
        try:
            with urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read())
                return data, dict(resp.headers)
        except HTTPError as e:
            if e.code == 403:
                sys.exit(
                    'GitHub API rate limit exceeded (HTTP 403). '
                    'Set GITHUB_TOKEN to increase limits.'
                )
            raise


def _get_all_pages(url, token=None):
    """Paginate through all pages of a GitHub API list endpoint."""
    results = []
    while url:
        data, headers = _get(url, token)
        results.extend(data)
        link = headers.get('Link', '') or headers.get('link', '') or ''
        next_url = None
        for part in link.split(','):
            part = part.strip()
            if 'rel="next"' in part:
                next_url = part.split(';')[0].strip().strip('<>')
                break
        url = next_url
    return results


def fetch_releases(org, since, token=None, required_topics=None):
    """Return a list of release dicts for `org` published on or after `since`.

    If `required_topics` is given (a list of strings), only repos that carry
    ALL of those topics are included.
    """
    since_dt = datetime.fromisoformat(since).replace(tzinfo=timezone.utc)
    required_topics = [t.lower() for t in required_topics] if required_topics else []

    print(f'Fetching repos for {org}...', file=sys.stderr)
    repos = _get_all_pages(
        f'https://api.github.com/orgs/{org}/repos?sort=updated&per_page=100',
        token,
    )

    if required_topics:
        before = len(repos)
        repos = [
            r for r in repos
            if all(t in [x.lower() for x in r.get('topics', [])] for t in required_topics)
        ]
        print(
            f'Filtered to {len(repos)}/{before} repos with topics: {required_topics}',
            file=sys.stderr,
        )

    releases = []
    for repo in repos:
        name = repo['name']
        try:
            repo_releases = _get_all_pages(
                f'https://api.github.com/repos/{org}/{name}/releases?per_page=100',
                token,
            )
        except Exception as e:
            print(f'  Warning: could not fetch releases for {name}: {e}', file=sys.stderr)
            continue

        for rel in repo_releases:
            if rel.get('draft') or rel.get('prerelease'):
                continue
            published = rel.get('published_at') or rel.get('created_at', '')
            if not published:
                continue
            pub_dt = datetime.fromisoformat(published.replace('Z', '+00:00'))
            if pub_dt < since_dt:
                continue
            releases.append({
                'repo': name,
                'repo_url': repo['html_url'],
                'repo_desc': (repo.get('description') or '').strip(),
                'tag': rel['tag_name'],
                'url': rel['html_url'],
                'published': pub_dt,
                'body': (rel.get('body') or '').strip(),
            })

    releases.sort(key=lambda r: r['published'])
    return releases


def format_releases_markdown(releases):
    """Return Markdown body for the releases section (no top-level heading)."""
    if not releases:
        return '_No new releases in this period._\n'

    lines = []
    by_repo: dict = {}
    for r in releases:
        by_repo.setdefault(r['repo'], []).append(r)

    for repo, rels in by_repo.items():
        first = rels[0]
        desc = f'\n_{first["repo_desc"]}_\n' if first['repo_desc'] else ''
        lines.append(f'## {repo}{desc}')
        for r in rels:
            date_str = r['published'].strftime('%B %-d, %Y')
            lines.append(f'Version [{r["tag"]}]({r["url"]}) was released on {date_str}.')
            if r['body']:
                lines.append('')
                lines.append(r['body'])
            lines.append('')

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        '--since', required=True, metavar='YYYY-MM-DD',
        help='Only include releases published on or after this date',
    )
    parser.add_argument(
        '--org', default='iterorganization',
        help='GitHub organization (default: iterorganization)',
    )
    parser.add_argument(
        '--topics', nargs='+', default=['imas', 'fusion'], metavar='TOPIC',
        help='Only include repos that have ALL of these topics (default: imas fusion)',
    )
    parser.add_argument(
        '--token', default=os.environ.get('GITHUB_TOKEN'),
        help='GitHub API token (or set GITHUB_TOKEN). Strongly recommended to avoid rate limits.',
    )
    parser.add_argument(
        '--output', '-o', default='-', metavar='FILE',
        help='Output file (default: stdout)',
    )
    args = parser.parse_args()

    if not args.token:
        print(
            'Warning: no GitHub token provided. '
            'Unauthenticated requests are rate-limited to 60/hour.',
            file=sys.stderr,
        )

    releases = fetch_releases(args.org, args.since, args.token, args.topics)
    print(f'Found {len(releases)} release(s) since {args.since}.', file=sys.stderr)

    md = format_releases_markdown(releases)

    if args.output == '-':
        print(md)
    else:
        with open(args.output, 'w') as f:
            f.write(md)
        print(f'Written to {args.output}', file=sys.stderr)


if __name__ == '__main__':
    main()
