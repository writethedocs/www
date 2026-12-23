#!/usr/bin/env python3
"""Check that every conference news post lists the conference's sponsors.

News posts go out as emails too, and each one thanks the sponsors with the
``sponsors-simplelist.rst`` template, which lists them from the conference
config. A post without it leaves the sponsors out of that email.

Checks the posts in ``conf/<city>/<year>/news/`` from FIRST_YEAR on.

Usage:
    python lint_news_sponsors.py docs
"""

import re
import sys
from pathlib import Path

FIRST_YEAR = 2027
POST_RE = re.compile(r"^(\.\. post::|```\{post\})", re.M)
LISTING_RE = re.compile(r":template:\s*\S*sponsors-simplelist\.rst")


def news_posts(docs_dir: Path) -> list[Path]:
    """Return the news posts of every conference from FIRST_YEAR on."""
    posts = []
    for page in sorted(docs_dir.glob("conf/*/*/news/*")):
        year = page.parent.parent.name
        if page.suffix not in (".rst", ".md") or not year.isdigit():
            continue
        if int(year) < FIRST_YEAR:
            continue
        if POST_RE.search(page.read_text(encoding="utf-8")):
            posts.append(page)
    return posts


def main():
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <docs-dir>")
        sys.exit(2)

    docs_dir = Path(sys.argv[1])
    if not docs_dir.is_dir():
        print(f"ERROR: {docs_dir} is not a directory")
        sys.exit(2)

    posts = news_posts(docs_dir)
    missing = [p for p in posts if not LISTING_RE.search(p.read_text(encoding="utf-8"))]
    for post in missing:
        print(f"{post.relative_to(docs_dir)}: no sponsor listing")

    if missing:
        print()
        print("ERROR: Found news posts that don't list the sponsors.")
        print('Add a "Thanks to our sponsors" section that uses the')
        print("sponsors-simplelist.rst template, as the other news posts do.")
        sys.exit(1)
    print(f"OK: All {len(posts)} news posts list the sponsors.")


if __name__ == "__main__":
    main()
