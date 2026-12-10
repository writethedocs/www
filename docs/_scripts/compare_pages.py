#!/usr/bin/env python3
"""Compare the built site at two git refs, page by page.

Builds each ref in its own git worktree, then reports which pages were added
or removed, which pages changed, and what changed in them. Changes that
repeat across pages (a template or config change) are reported once, with
the list of pages they appear on. With --screenshots it also takes before
and after screenshots of the changed pages at desktop and phone width.

Usage, from the repository root:

    # main against the working tree, uncommitted changes included
    uv run python docs/_scripts/compare_pages.py main

    # two refs
    uv run python docs/_scripts/compare_pages.py main my-branch

    # fast mode: build and compare one part of the site only
    uv run python docs/_scripts/compare_pages.py main --path conf/portland/2027

    # with screenshots, ready to attach to a pull request
    uv sync --group screenshots
    uv run python docs/_scripts/compare_pages.py main --screenshots

The report goes to docs/_build/page-compare/ (change with --out):

    report.md         summary, page lists and the grouped changes
    report.json       the same, for scripts
    index.html        the report with the screenshots side by side
    diffs/            one full diff per changed page
    screenshots/      before, after and side-by-side PNGs (with --screenshots)

Exit codes:

    0   compared; no differences, or differences without --exit-code
    1   differences found, and --exit-code was given
    2   the "after" build has a problem that would break the site: pages
        dropped from the build, or warnings that "before" doesn't have
        (Read the Docs treats warnings as errors). The report is still written.
    3   could not compare: a build failed, or a ref doesn't exist

What is ignored as noise, so that only real changes show up:

    * whitespace between and inside tags, HTML comments, attribute order
      and the order of class names
    * ``?v=...`` cache-busting suffixes on stylesheets and scripts
    * the number Sphinx adds to images that share a file name
      (``_images/photo1.jpg``): images are compared by content instead
    * the build time in Atom feeds, and the order of URLs in sitemap.xml
    * the random banner photo on conference pages before 2026: both builds
      run with Jinja's ``random`` filter pinned to a choice that depends
      only on the page and the list it picks from
    * the search index and other files derived from the pages

Both builds run on the same day with the same environment, so content that
depends on today's date or on environment variables is the same in both.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import dataclasses
import datetime
import difflib
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import textwrap
import threading
import zlib
from collections import Counter, defaultdict
from pathlib import Path

SCRIPT = Path(__file__).resolve()
SOURCE_SUFFIXES = (".rst", ".md")

EXIT_OK = 0
EXIT_DIFFERENT = 1
EXIT_BROKEN = 2
EXIT_FAILED = 3


class CompareError(Exception):
    """The comparison could not be made."""


# --- Normalizing a page -------------------------------------------------------
#
# A page is turned into an outline: one line per tag or per line of text,
# indented by depth. Two pages are the same when their outlines are the same,
# and the diff of two outlines is what the report shows.

# Whitespace is kept as written inside these.
VERBATIM_TAGS = {"pre", "textarea"}
# Each non-blank line is kept, stripped.
CODE_TAGS = {"script", "style"}
# Attributes that hold a URL, where cache-busters and image names are normalized.
# Sphinx uses an image's path as its alt text when the page gives none.
URL_ATTRIBUTES = {"href", "src", "poster", "data-src", "content", "alt"}
# Sphinx adds a checksum to the stylesheets and scripts it knows about.
CACHE_BUSTER = re.compile(r"\?(?:v|digest)=[0-9a-f]{6,}$")
# Sphinx copies images to _images/, numbering those whose names collide.
IMAGE_URL = re.compile(r"((?:\.\./)*|/)(_images/[^\s\"')?#&<]+)")
NUMBERED_NAME = re.compile(r"\d+(\.\w+)$")
# docutils numbers the ids it makes up (id7), so adding one section renumbers
# every later one on the page.
AUTO_ID = re.compile(r"(^|#)id\d+$")
WRAP = 100


def normalize_url(value: str, image_hashes: dict[str, str] | None = None) -> str:
    """Drop cache-busters, and name images in ``_images/`` by their content."""
    value = CACHE_BUSTER.sub("", value)
    if image_hashes is None or "_images/" not in value:
        return value

    def by_content(match: re.Match) -> str:
        digest = image_hashes.get(match.group(2))
        if digest is None:
            return match.group(0)
        name = NUMBERED_NAME.sub(r"\1", match.group(2))
        return f"{match.group(1)}{name}#{digest}"

    return IMAGE_URL.sub(by_content, value)


def _text_lines(text: str | None, indent: str, mode: str) -> list[str]:
    if not text:
        return []
    if mode == "verbatim":
        return [indent + line.rstrip() for line in text.strip("\n").split("\n")]
    if mode == "code":
        return [indent + line.strip() for line in text.split("\n") if line.strip()]
    collapsed = " ".join(text.split())
    if not collapsed:
        return []
    return [indent + line for line in textwrap.wrap(
        collapsed, WRAP, break_long_words=False, break_on_hyphens=False)]


def _start_tag(element, image_hashes) -> str:
    parts = [element.tag]
    for name, value in sorted(element.attrib.items()):
        if name == "class":
            value = " ".join(sorted(value.split()))
        elif name in URL_ATTRIBUTES or name == "style" or name == "srcset":
            value = AUTO_ID.sub(r"\1id-N", normalize_url(value.strip(), image_hashes))
        elif name == "id":
            value = AUTO_ID.sub(r"\1id-N", value.strip())
        else:
            value = " ".join(value.split())
        parts.append(f'{name}="{value}"')
    return "<" + " ".join(parts) + ">"


def normalize_html(source: bytes | str, image_hashes: dict[str, str] | None = None,
                   checkout: str = "") -> list[str]:
    """Return the outline of an HTML page, with the noise taken out.

    ``image_hashes`` maps a path such as ``_images/photo1.jpg`` to a hash of
    that file, so that an image keeps its identity when Sphinx renumbers it.
    ``checkout`` is the folder the page was built from, which docutils names
    in the messages it leaves in a page.
    """
    import lxml.html

    if isinstance(source, str):
        source = source.encode("utf-8")
    if checkout:
        source = source.replace(checkout.encode("utf-8"), b"<checkout>")
    if not source.strip():
        return []
    root = lxml.html.document_fromstring(source, parser=lxml.html.HTMLParser(encoding="utf-8"))
    lines: list[str] = []

    def walk(element, depth: int, mode: str) -> None:
        indent = "  " * depth
        if not isinstance(element.tag, str):
            # A comment or processing instruction: only its tail is content.
            lines.extend(_text_lines(element.tail, indent, mode))
            return
        lines.append(indent + _start_tag(element, image_hashes))
        inner = mode
        if element.tag in VERBATIM_TAGS:
            inner = "verbatim"
        elif element.tag in CODE_TAGS:
            inner = "code"
        lines.extend(_text_lines(element.text, indent + "  ", inner))
        for child in element:
            walk(child, depth + 1, inner)
        lines.extend(_text_lines(element.tail, indent, mode))

    walk(root, 0, "text")
    return lines


def is_text_line(line: str) -> bool:
    """Whether an outline line is text a reader sees, not a tag."""
    return not line.lstrip().startswith("<")


FEED_UPDATED = re.compile(rb"<updated>[^<]*</updated>")


def normalize_feed(source: bytes, checkout: str = "",
                   image_hashes: dict[str, str] | None = None) -> bytes:
    """Blank the feed's own build time; each entry keeps its date."""
    if checkout:
        source = source.replace(checkout.encode("utf-8"), b"<checkout>")
    if image_hashes and b"_images/" in source:
        source = normalize_url(source.decode("utf-8", "replace"), image_hashes).encode("utf-8")
    head, entry, rest = source.partition(b"<entry")
    return FEED_UPDATED.sub(b"<updated/>", head) + entry + rest


def sitemap_urls(source: bytes) -> list[str]:
    """The URLs of a sitemap, sorted: a parallel build writes them in any order."""
    return sorted(re.findall(r"<loc>([^<]*)</loc>", source.decode("utf-8", "replace")))


# --- Listing and comparing two builds -----------------------------------------

# Derived from the pages, or different on every build.
IGNORED_FILES = {"searchindex.js", "objects.inv", ".buildinfo", ".buildinfo.bak"}
ASSET_DIRS = ("_static/", "_images/", "_downloads/")


def page_url(path: str) -> str:
    """``conf/x/index.html`` as the site path ``conf/x/``."""
    if path == "index.html":
        return "/"
    if path.endswith("/index.html"):
        return path[: -len("index.html")]
    return path


def in_scope(path: str, scopes: list[str]) -> bool:
    if not scopes:
        return True
    return any(path == s or path.startswith(s.rstrip("/") + "/") for s in scopes)


def list_files(root: Path) -> dict[str, Path]:
    return {
        p.relative_to(root).as_posix(): p
        for p in root.rglob("*")
        if p.is_file() and p.name not in IGNORED_FILES
    }


def is_page(path: str) -> bool:
    return path.endswith(".html") and not path.startswith(ASSET_DIRS)


def file_hash(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:10]


def image_hashes(root: Path) -> dict[str, str]:
    images = root / "_images"
    if not images.is_dir():
        return {}
    return {
        p.relative_to(root).as_posix(): file_hash(p)
        for p in images.rglob("*") if p.is_file()
    }


@dataclasses.dataclass
class Hunk:
    """One block of changed lines in a page."""

    lines: list[str]
    text_changed: bool
    signature: str
    changed: list[str] = dataclasses.field(default_factory=list)


@dataclasses.dataclass
class PageChange:
    path: str
    hunks: list[Hunk]
    diff: list[str]

    @property
    def text_changed(self) -> bool:
        return any(h.text_changed for h in self.hunks)


def diff_outlines(before: list[str], after: list[str], path: str = "page") -> PageChange | None:
    """Diff two outlines. Returns None when they are the same."""
    if before == after:
        return None
    diff = list(difflib.unified_diff(
        before, after, f"before/{path}", f"after/{path}", n=CONTEXT, lineterm=""))
    # One hunk for each run of changed lines, so that two changes that
    # happen to be close together on one page are still recognized apart.
    hunks: list[Hunk] = []
    matcher = difflib.SequenceMatcher(None, before, after, autojunk=False)
    for tag, a1, a2, b1, b2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        lines = [" " + line for line in before[max(0, a1 - CONTEXT):a1]]
        lines += ["-" + line for line in before[a1:a2]]
        lines += ["+" + line for line in after[b1:b2]]
        lines += [" " + line for line in before[a2:a2 + CONTEXT]]
        hunks.append(_make_hunk(lines, path))
    return PageChange(path, hunks, diff)


CONTEXT = 3
LINK = re.compile(r"""\b(href|src)="([^"]*)\"""")


def absolute_links(line: str, path: str) -> str:
    """Rewrite the relative links in an outline line as paths from the site root."""
    base = posixpath.dirname("/" + path)

    def resolve(match: re.Match) -> str:
        target = match.group(2)
        if not target or target.startswith(("/", "#", "?")) or re.match(r"[a-z][a-z0-9+.-]*:", target):
            return match.group(0)
        resolved = posixpath.normpath(posixpath.join(base, target))
        if target.endswith("/") and resolved != "/":
            resolved += "/"
        return f'{match.group(1)}="{resolved}"'

    return LINK.sub(resolve, line)


def _make_hunk(lines: list[str], path: str = "") -> Hunk:
    # The signature is the changed lines alone, without indentation or
    # context, so the same change is recognized on pages that nest it at a
    # different depth or surround it with different content. Relative links
    # are resolved, so it is also recognized at a different depth of the site.
    changed = [line[0] + absolute_links(line[1:].strip(), path)
               for line in lines if line[:1] in "+-"]
    text_changed = any(is_text_line(line[1:]) for line in changed)
    signature = hashlib.sha1("\n".join(changed).encode("utf-8")).hexdigest()[:12]
    return Hunk(lines, text_changed, signature, changed)


SELF_LINK = 'href="#"'
ANY_LINK = re.compile(r'href="[^"]*"')


def same_but_for_self_links(one: list[str], other: list[str]) -> bool:
    """Whether two changes differ only where a page links to itself.

    A menu links the page it is on as ``#``, so a change to the menu is a
    little different on each page that the menu lists.
    """
    if len(one) != len(other):
        return False
    for a, b in zip(one, other):
        if a != b and not ((SELF_LINK in a or SELF_LINK in b)
                           and ANY_LINK.sub("", a) == ANY_LINK.sub("", b)):
            return False
    return True


@dataclasses.dataclass
class ChangeGroup:
    """One change, and every page it appears on."""

    signature: str
    lines: list[str]
    text_changed: bool
    pages: list[str]
    changed: list[str] = dataclasses.field(default_factory=list)


def group_changes(changes: list[PageChange]) -> list[ChangeGroup]:
    """Group identical hunks across pages, most widespread first."""
    groups: dict[str, ChangeGroup] = {}
    for change in changes:
        for hunk in change.hunks:
            group = groups.get(hunk.signature)
            if group is None:
                group = groups[hunk.signature] = ChangeGroup(
                    hunk.signature, hunk.lines, hunk.text_changed, [], hunk.changed)
            if change.path not in group.pages:
                group.pages.append(change.path)
    # Fold in the copies of a change that differ only by a page's link to itself.
    by_size = sorted(groups.values(), key=lambda g: -len(g.pages))
    kept: list[ChangeGroup] = []
    for group in by_size:
        match = next((k for k in kept if len(k.changed) == len(group.changed)
                      and same_but_for_self_links(k.changed, group.changed)), None)
        if match is None:
            kept.append(group)
        else:
            match.pages += [p for p in group.pages if p not in match.pages]
    # Changes that appear on exactly the same pages are one change in
    # several places, so they are shown together.
    merged: dict[tuple[str, ...], ChangeGroup] = {}
    for group in kept:
        key = tuple(sorted(group.pages))
        if key in merged:
            merged[key].lines += ["@@"] + dedent(group.lines)
            merged[key].text_changed |= group.text_changed
        else:
            group.lines = dedent(group.lines)
            merged[key] = group
    return sorted(merged.values(), key=lambda g: (-len(g.pages), g.pages[0]))


def dedent(lines: list[str]) -> list[str]:
    """Take the shared indentation off a hunk, keeping the +/- column."""
    depth = min((len(line[1:]) - len(line[1:].lstrip()) for line in lines if line[1:].strip()),
                default=0)
    return [line[:1] + line[1 + depth:] for line in lines]


def summarize_pages(pages: list[str], depth: int = 3, limit: int = 6) -> str:
    """``conf/portland/2027/ (12), conf/berlin/2026/ (3)`` for a list of pages."""
    if len(pages) <= 3:
        return ", ".join(page_url(p) for p in pages)
    counts = Counter()
    for page in pages:
        parts = page_url(page).strip("/").split("/")
        counts["/".join(parts[:depth]) + "/" if len(parts) > depth else page_url(page)] += 1
    if len(counts) > limit and depth > 1:
        return summarize_pages(pages, depth - 1, limit)
    shown = [f"{name} ({n})" if n > 1 else name for name, n in counts.most_common(limit)]
    if len(counts) > limit:
        shown.append(f"and {len(counts) - limit} more places")
    return ", ".join(shown)


@dataclasses.dataclass
class Comparison:
    scopes: list[str]
    pages_before: int = 0
    pages_after: int = 0
    added: list[str] = dataclasses.field(default_factory=list)
    removed: list[str] = dataclasses.field(default_factory=list)
    changed: list[PageChange] = dataclasses.field(default_factory=list)
    groups: list[ChangeGroup] = dataclasses.field(default_factory=list)
    assets_added: list[str] = dataclasses.field(default_factory=list)
    assets_removed: list[str] = dataclasses.field(default_factory=list)
    assets_changed: list[str] = dataclasses.field(default_factory=list)
    # A changed stylesheet or script, and the pages that load it.
    asset_pages: dict[str, list[str]] = dataclasses.field(default_factory=dict)
    other_changed: list[str] = dataclasses.field(default_factory=list)

    @property
    def different(self) -> bool:
        return bool(self.added or self.removed or self.changed or self.assets_added
                    or self.assets_removed or self.assets_changed or self.other_changed)


def _normalize_page(args: tuple[str, dict[str, str], str]) -> list[str]:
    path, hashes, checkout = args
    return normalize_html(Path(path).read_bytes(), hashes, checkout)


def _linked_assets(outline: list[str]) -> set[str]:
    found = set()
    for line in outline:
        stripped = line.lstrip()
        if stripped.startswith(("<link ", "<script ")):
            match = re.search(r'(?:href|src)="(?:\.\./)*/?(_static/[^"#?]+)', stripped)
            if match:
                found.add(match.group(1))
    return found


def compare_builds(before: Path, after: Path, scopes: list[str] | None = None,
                   workers: int | None = None, checkouts: tuple[str, str] = ("", "")) -> Comparison:
    """Compare two built sites. ``checkouts`` are the folders they were built from."""
    scopes = scopes or []
    result = Comparison(scopes)
    files_before, files_after = list_files(before), list_files(after)
    pages_before = {p for p in files_before if is_page(p) and in_scope(p, scopes)}
    pages_after = {p for p in files_after if is_page(p) and in_scope(p, scopes)}
    result.pages_before, result.pages_after = len(pages_before), len(pages_after)
    result.added = sorted(pages_after - pages_before)
    result.removed = sorted(pages_before - pages_after)

    # Everything that isn't a page: assets, feeds, the sitemap. Images that
    # Sphinx copied to _images/ are left to the pages, which name them by
    # content: two that share a file name can swap numbers between builds.
    hashes_before, hashes_after = image_hashes(before), image_hashes(after)
    others = {p for p in set(files_before) | set(files_after)
              if not is_page(p) and not p.startswith("_images/")}
    for path in sorted(others):
        is_asset = path.startswith(ASSET_DIRS)
        if not is_asset and not in_scope(path, scopes):
            continue
        a, b = files_before.get(path), files_after.get(path)
        if a is None or b is None:
            if is_asset:
                (result.assets_added if a is None else result.assets_removed).append(path)
            elif not is_asset:
                result.other_changed.append(path)
            continue
        if a.stat().st_size == b.stat().st_size and a.read_bytes() == b.read_bytes():
            continue
        if path.endswith("atom.xml"):
            if normalize_feed(a.read_bytes(), checkouts[0], hashes_before) != normalize_feed(
                    b.read_bytes(), checkouts[1], hashes_after):
                result.other_changed.append(path)
        elif path == "sitemap.xml":
            if sitemap_urls(a.read_bytes()) != sitemap_urls(b.read_bytes()) and not scopes:
                result.other_changed.append(path)
        elif is_asset:
            result.assets_changed.append(path)
        else:
            result.other_changed.append(path)

    # Pages: skip the byte-identical ones, normalize the rest.
    candidates = sorted(
        p for p in pages_before & pages_after
        if files_before[p].read_bytes() != files_after[p].read_bytes())
    jobs = [(str(files_before[p]), hashes_before, checkouts[0]) for p in candidates]
    jobs += [(str(files_after[p]), hashes_after, checkouts[1]) for p in candidates]
    if len(candidates) > 40 and (workers or os.cpu_count() or 1) > 1:
        with concurrent.futures.ProcessPoolExecutor(workers) as pool:
            outlines = list(pool.map(_normalize_page, jobs, chunksize=16))
    else:
        outlines = [_normalize_page(job) for job in jobs]
    for index, path in enumerate(candidates):
        change = diff_outlines(outlines[index], outlines[index + len(candidates)], path)
        if change:
            result.changed.append(change)
    result.groups = group_changes(result.changed)

    # Which pages load each changed stylesheet or script: their HTML may be
    # the same while they look different.
    watched = {a for a in result.assets_changed if a.endswith((".css", ".js"))}
    if watched:
        users: dict[str, list[str]] = defaultdict(list)
        for path in sorted(pages_after):
            head = files_after[path].read_bytes()
            for asset in watched:
                if asset.encode() in head:
                    users[asset].append(path)
        result.asset_pages = dict(users)
    return result


# --- Building a ref -----------------------------------------------------------


def pinned_random(context, seq):
    """A stand-in for Jinja's ``random`` filter that always picks the same item.

    The choice depends on the page and on the list, so different pages still
    get different items, and a page keeps its item from build to build.
    """
    try:
        items = list(seq)
    except TypeError:
        return seq
    if not items:
        return context.environment.undefined("No random item, sequence was empty.")
    key = f"{context.get('pagename', '')}|{items!r}".encode("utf-8")
    return items[zlib.crc32(key) % len(items)]


def run_sphinx(argv: list[str]) -> int:
    """Run sphinx-build with ``random`` pinned. Runs inside each ref's own environment."""
    import jinja2.defaults
    from jinja2 import pass_context

    jinja2.defaults.DEFAULT_FILTERS["random"] = pass_context(pinned_random)
    from sphinx.cmd.build import main as sphinx_main

    return sphinx_main(argv)


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if done.returncode:
        raise CompareError(f"git {' '.join(args)} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def source_files(docs: Path, scopes: list[str]) -> list[str]:
    """The source files under the scopes, for a build that writes only those pages."""
    found: list[str] = []
    for scope in scopes:
        base = docs / scope
        if base.is_dir():
            found += [str(p) for p in sorted(base.rglob("*")) if p.suffix in SOURCE_SUFFIXES]
        else:
            found += [str(p) for suffix in SOURCE_SUFFIXES
                      if (p := docs / (scope.rstrip("/") + suffix)).is_file()]
    return found


# Raise this when a change to this script changes what a build produces, so
# that builds cached earlier in the day are made again.
BUILD_RECIPE = 1

# git can't add two worktrees at once.
WORKTREE_LOCK = threading.Lock()

# Sphinx says this whenever it writes only some of the pages.
PARTIAL_BUILD_WARNING = "search index couldn't be loaded"


@dataclasses.dataclass
class Build:
    label: str
    sha: str
    html: Path
    warnings: list[str]
    dropped: list[str]
    checkout: str = ""
    cached: bool = False


def read_warnings(path: Path, docs: Path) -> list[str]:
    """Warnings from a build, with the checkout's own path taken out."""
    if not path.is_file():
        return []
    warnings = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = re.sub(r"\x1b\[[0-9;]*m", "", line).replace(str(docs) + os.sep, "").strip()
        if line and PARTIAL_BUILD_WARNING not in line:
            warnings.append(line)
    return warnings


def dropped_pages(doctrees: Path, html_dir: Path, scopes: list[str], partial: bool) -> list[str]:
    """Source documents that were read but have no page in the output.

    A parallel Sphinx build can lose pages when a template fails and still
    report success, so every doctree is checked against the output.
    """
    missing = []
    for doctree in sorted(doctrees.rglob("*.doctree")):
        name = doctree.relative_to(doctrees).with_suffix("").as_posix()
        if name == "index" or name.endswith("/index"):
            page = f"{name}.html"
        else:
            page = f"{name}/index.html"
        if partial and not in_scope(page, scopes):
            continue
        if not (html_dir / page).is_file():
            missing.append(name)
    return missing


def _remove_worktree(repo: Path, checkout: Path) -> None:
    subprocess.run(["git", "-C", str(repo), "worktree", "remove", "--force", str(checkout)],
                   capture_output=True)
    shutil.rmtree(checkout, ignore_errors=True)
    git(repo, "worktree", "prune")


def build(repo: Path, ref: str | None, cache: Path, scopes: list[str], fast: bool,
          jobs: str, use_cache: bool, log=print) -> Build:
    """Build a ref in its own worktree, or the working tree when ref is None."""
    today = datetime.date.today().isoformat()
    scope_key = hashlib.sha1("\n".join(scopes).encode()).hexdigest()[:6] if fast and scopes else "all"
    if ref is None:
        label, sha = "working tree", git(repo, "rev-parse", "--short=12", "HEAD") + "+"
        checkout, out = repo, cache / "builds" / "working-tree"
    else:
        sha = git(repo, "rev-parse", "--short=12", "--verify", f"{ref}^{{commit}}")
        label = ref if ref.startswith(sha[:7]) else f"{ref} ({sha[:9]})"
        checkout = cache / "worktrees" / sha
        out = cache / "builds" / f"{sha}-{scope_key}-{today}-b{BUILD_RECIPE}"
    html_dir, doctrees, warning_file = out / "html", out / "doctrees", out / "warnings.txt"
    docs = checkout / "docs"
    partial = bool(fast and scopes)

    if ref is not None and use_cache and (out / "complete").is_file():
        dropped = json.loads((out / "complete").read_text())["dropped"]
        return Build(label, sha, html_dir, read_warnings(warning_file, docs), dropped,
                     str(checkout), cached=True)

    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    if ref is not None:
        with WORKTREE_LOCK:
            _remove_worktree(repo, checkout)
            checkout.parent.mkdir(parents=True, exist_ok=True)
            git(repo, "worktree", "add", "--detach", str(checkout), sha)
    try:
        files = source_files(docs, scopes) if partial else []
        partial = bool(files)
        command = [
            "uv", "run", "--frozen", "python", str(SCRIPT), "--run-sphinx",
            "-b", "dirhtml", "-j", jobs, "-q", "-w", str(warning_file),
            "-d", str(doctrees), ".", str(html_dir), *files,
        ]
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        log(f"Building {label}{' (' + ', '.join(scopes) + ' only)' if partial else ''}...")
        with open(out / "build.log", "w") as build_log:
            done = subprocess.run(command, cwd=docs, env=env, stdout=build_log,
                                  stderr=subprocess.STDOUT)
        if done.returncode:
            tail = "\n".join((out / "build.log").read_text(errors="replace").splitlines()[-25:])
            raise CompareError(
                f"The build of {label} failed (exit {done.returncode}). "
                f"Full log: {out / 'build.log'}\n{tail}")
        dropped = dropped_pages(doctrees, html_dir, scopes, partial)
        warnings = read_warnings(warning_file, docs)
        shutil.rmtree(doctrees, ignore_errors=True)
        (out / "complete").write_text(json.dumps({"dropped": dropped}))
        return Build(label, sha, html_dir, warnings, dropped, str(checkout))
    finally:
        if ref is not None:
            with WORKTREE_LOCK:
                _remove_worktree(repo, checkout)


def prune_cache(cache: Path, keep: int) -> None:
    """Keep the most recently used builds; a build is about 250 MB."""
    builds = cache / "builds"
    if not builds.is_dir():
        return
    old = sorted((p for p in builds.iterdir() if p.name != "working-tree"),
                 key=lambda p: p.stat().st_mtime, reverse=True)[keep:]
    for path in old:
        shutil.rmtree(path, ignore_errors=True)


# --- Reports ------------------------------------------------------------------

MAX_GROUP_LINES = 60
MAX_LISTED = 40


def _page_list(pages: list[str], limit: int = MAX_LISTED) -> list[str]:
    lines = [f"- `{page_url(p)}`" for p in pages[:limit]]
    if len(pages) > limit:
        lines.append(f"- and {len(pages) - limit} more (all in report.json)")
    return lines


def _plural(n: int, word: str) -> str:
    return f"{n:,} {word}" + ("" if n == 1 else "s")


def new_warnings(before: Build, after: Build) -> list[str]:
    remaining = Counter(before.warnings)
    fresh = []
    for warning in after.warnings:
        if remaining[warning]:
            remaining[warning] -= 1
        else:
            fresh.append(warning)
    return fresh


def summary_lines(result: Comparison, before: Build, after: Build) -> list[str]:
    text = sum(1 for c in result.changed if c.text_changed)
    lines = [
        f"Pages: {result.pages_before:,} before, {result.pages_after:,} after"
        + (f" (under {', '.join(result.scopes)})" if result.scopes else ""),
        f"Added: {len(result.added)}  Removed: {len(result.removed)}  "
        f"Changed: {len(result.changed)}"
        + (f" ({text} with text changes, {len(result.changed) - text} markup only)"
           if result.changed else ""),
    ]
    if result.changed:
        lines.append(f"Distinct changes: {len(result.groups)}")
    assets = len(result.assets_added) + len(result.assets_removed) + len(result.assets_changed)
    if assets:
        lines.append(
            f"Assets: {len(result.assets_changed)} changed, {len(result.assets_added)} added, "
            f"{len(result.assets_removed)} removed")
    if result.other_changed:
        lines.append(f"Feeds and other files changed: {len(result.other_changed)}")
    fresh = new_warnings(before, after)
    if fresh:
        lines.append(f"New build warnings: {len(fresh)}")
    if after.dropped:
        lines.append(f"Pages dropped from the after build: {len(after.dropped)}")
    if before.dropped:
        lines.append(f"Pages dropped from the before build: {len(before.dropped)}")
    return lines


def write_markdown(result: Comparison, before: Build, after: Build,
                   shots: list[dict], image_base: str = "") -> str:
    out = [f"# Page comparison: {before.label} to {after.label}", ""]
    out += [f"- {line}" for line in summary_lines(result, before, after)]
    out.append("")
    if not result.different:
        out += ["The two builds are the same.", ""]

    fresh = new_warnings(before, after)
    if after.dropped or fresh or before.dropped:
        out += ["## Build problems", ""]
        if after.dropped:
            out += ["These source documents were read, but the after build wrote no page "
                    "for them. A template error in a parallel build does this without "
                    "failing the build.", ""]
            out += [f"- `{name}`" for name in after.dropped[:MAX_LISTED]] + [""]
        if before.dropped:
            out += [f"The before build dropped {_plural(len(before.dropped), 'page')} too: "
                    + ", ".join(f"`{n}`" for n in before.dropped[:10]), ""]
        if fresh:
            out += ["Warnings in the after build that the before build doesn't have "
                    "(Read the Docs fails the build on any warning):", "", "```"]
            out += fresh[:MAX_LISTED] + ["```", ""]

    if result.added:
        out += [f"## Pages added ({len(result.added)})", ""] + _page_list(result.added) + [""]
    if result.removed:
        out += [f"## Pages removed ({len(result.removed)})", ""] + _page_list(result.removed) + [""]

    if result.groups:
        out += [f"## Changes ({len(result.groups)})", "",
                "Each change is shown once, with the pages it appears on. "
                "The full diff of every page is in `diffs/`.", ""]
        for number, group in enumerate(result.groups, 1):
            kind = "text" if group.text_changed else "markup only"
            out += [f"### {number}. {_plural(len(group.pages), 'page')}, {kind}", "",
                    summarize_pages(group.pages), ""]
            if 3 < len(group.pages) <= 12:
                out += _page_list(group.pages) + [""]
            shown = group.lines[:MAX_GROUP_LINES]
            out += ["```diff"] + shown
            if len(group.lines) > MAX_GROUP_LINES:
                out.append(f"... {len(group.lines) - MAX_GROUP_LINES} more lines in "
                           f"diffs/{group.pages[0]}.diff")
            out += ["```", ""]

    if result.assets_changed or result.assets_added or result.assets_removed:
        out += ["## Assets", ""]
        for path in result.assets_changed[:MAX_LISTED]:
            users = result.asset_pages.get(path)
            note = f", loaded by {_plural(len(users), 'page')}" if users else ""
            out.append(f"- changed: `{path}`{note}")
        if len(result.assets_changed) > MAX_LISTED:
            out.append(f"- and {len(result.assets_changed) - MAX_LISTED} more changed")
        out += [f"- added: `{p}`" for p in result.assets_added[:MAX_LISTED]]
        out += [f"- removed: `{p}`" for p in result.assets_removed[:MAX_LISTED]]
        out.append("")

    if result.other_changed:
        out += ["## Feeds and other files", ""]
        out += [f"- `{p}`" for p in result.other_changed[:MAX_LISTED]]
        if len(result.other_changed) > MAX_LISTED:
            out.append(f"- and {len(result.other_changed) - MAX_LISTED} more")
        out.append("")

    if shots:
        out += ["## Screenshots", ""]
        for shot in shots:
            title = f"`{page_url(shot['page'])}`, {shot['viewport']}"
            if shot["status"] == "same":
                out.append(f"- {title}: looks the same")
            elif shot["status"] == "failed":
                out.append(f"- {title}: could not be taken ({shot.get('error', '')})")
            else:
                picture = shot.get("compare") or shot.get("after") or shot.get("before")
                out += [f"**{title}**" + (" (new page)" if shot["status"] == "added" else ""),
                        "", f"![{page_url(shot['page'])} {shot['viewport']}]"
                            f"({image_base}{picture})", ""]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def write_html(markdown_report: str, title: str) -> str:
    """A plain, self-contained HTML version of the report."""
    body: list[str] = []
    in_code = in_list = False
    for line in markdown_report.splitlines():
        if line.startswith("```"):
            body.append("</pre>" if in_code else "<pre>")
            in_code = not in_code
            continue
        if in_code:
            cls = {"+": "add", "-": "del"}.get(line[:1], "")
            body.append(f'<span class="{cls}">{html.escape(line)}</span>')
            continue
        if in_list and not line.startswith("- "):
            body.append("</ul>")
            in_list = False
        escaped = re.sub(r"`([^`]*)`", r"<code>\1</code>", html.escape(line))
        escaped = re.sub(r"\*\*([^*]*)\*\*", r"<strong>\1</strong>", escaped)
        image = re.match(r"!\[([^\]]*)\]\(([^)]*)\)", line)
        if image:
            body.append(f'<p><a href="{html.escape(image.group(2))}"><img alt="'
                        f'{html.escape(image.group(1))}" src="{html.escape(image.group(2))}"></a></p>')
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            body.append(f"<h{level}>{escaped.lstrip('# ')}</h{level}>")
        elif line.startswith("- "):
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{escaped[2:]}</li>")
        elif line.strip():
            body.append(f"<p>{escaped}</p>")
    if in_list:
        body.append("</ul>")
    return (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>{html.escape(title)}</title><style>"
        "body{font:16px/1.5 system-ui,sans-serif;max-width:1100px;margin:2rem auto;padding:0 1rem;color:#222}"
        "pre{background:#f6f8fa;padding:1rem;overflow:auto;font-size:13px;line-height:1.4}"
        "pre{white-space:normal}pre span{display:block;white-space:pre;min-height:1.4em}"
        ".add{background:#e6ffec}.del{background:#ffebe9}"
        "img{max-width:100%;border:1px solid #ccc}code{background:#f0f0f0;padding:0 .2em}"
        "</style></head><body>\n" + "\n".join(body) + "\n</body></html>\n")


def write_reports(out: Path, result: Comparison, before: Build, after: Build,
                  shots: list[dict], image_base: str = "") -> None:
    out.mkdir(parents=True, exist_ok=True)
    diffs = out / "diffs"
    shutil.rmtree(diffs, ignore_errors=True)
    for change in result.changed:
        target = diffs / f"{change.path}.diff"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(change.diff) + "\n", encoding="utf-8")
    markdown_report = write_markdown(result, before, after, shots, image_base)
    (out / "report.md").write_text(markdown_report, encoding="utf-8")
    (out / "index.html").write_text(
        write_html(write_markdown(result, before, after, shots),
                   f"Page comparison: {before.label} to {after.label}"), encoding="utf-8")
    data = {
        "before": {"ref": before.label, "sha": before.sha, "pages": result.pages_before,
                   "dropped": before.dropped},
        "after": {"ref": after.label, "sha": after.sha, "pages": result.pages_after,
                  "dropped": after.dropped},
        "scopes": result.scopes,
        "added": [page_url(p) for p in result.added],
        "removed": [page_url(p) for p in result.removed],
        "changed": [{"page": page_url(c.path), "text_changed": c.text_changed,
                     "changes": [h.signature for h in c.hunks]} for c in result.changed],
        "changes": [{"id": g.signature, "text_changed": g.text_changed,
                     "pages": [page_url(p) for p in g.pages], "diff": g.lines}
                    for g in result.groups],
        "assets": {"changed": result.assets_changed, "added": result.assets_added,
                   "removed": result.assets_removed, "pages": {
                       a: [page_url(p) for p in pages]
                       for a, pages in result.asset_pages.items()}},
        "other_changed": result.other_changed,
        "new_warnings": new_warnings(before, after),
        "screenshots": shots,
    }
    (out / "report.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def exit_code(result: Comparison, before: Build, after: Build, strict: bool) -> int:
    if after.dropped or new_warnings(before, after):
        return EXIT_BROKEN
    if strict and result.different:
        return EXIT_DIFFERENT
    return EXIT_OK


# --- Choosing pages to screenshot ---------------------------------------------


def screenshot_targets(result: Comparison, limit: int, asset_sample: int,
                       extra: list[str] | None = None) -> list[tuple[str, str]]:
    """Pick the pages to screenshot, as (page, reason) pairs.

    One page per distinct change comes first, so a template change that
    touches hundreds of pages is shown once; then new pages; then a few
    pages for each changed stylesheet, whose HTML may not have changed.
    """
    chosen: dict[str, str] = {}

    def add(page: str, reason: str) -> None:
        if page not in chosen and (len(chosen) < limit or reason == "asked for"):
            chosen[page] = reason

    for page in extra or []:
        page = page.strip("/")
        add(f"{page}/index.html" if page else "index.html", "asked for")
    for group in result.groups:
        if not any(p in chosen for p in group.pages):
            add(group.pages[0], "changed")
    for page in result.added:
        add(page, "added")
    for asset, pages in sorted(result.asset_pages.items()):
        if not asset.endswith(".css"):
            continue
        # Prefer front pages, which show the most of a stylesheet.
        ranked = sorted(pages, key=lambda p: (p.count("/"), p))
        for page in ranked[:asset_sample]:
            add(page, f"loads {asset}")
    return list(chosen.items())


# --- Command line -------------------------------------------------------------


def default_cache() -> Path:
    base = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    return Path(base) / "wtd-page-compare"


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compare the built site at two git refs, page by page.",
        epilog="See the top of this file for the report layout, exit codes and what counts as noise.")
    parser.add_argument("before", help="the git ref to compare from, for example main")
    parser.add_argument("after", nargs="?", help="the git ref to compare to (default: the working "
                        "tree, uncommitted changes included)")
    parser.add_argument("--path", action="append", default=[], metavar="PATH",
                        help="fast mode: only build and compare pages under this path, for "
                        "example conf/portland/2027 (repeatable)")
    parser.add_argument("--full-build", action="store_true",
                        help="with --path, still build the whole site and only limit the comparison")
    parser.add_argument("--out", type=Path, help="report folder (default: docs/_build/page-compare)")
    parser.add_argument("--exit-code", action="store_true",
                        help="exit with 1 when the builds differ, like git diff --exit-code")
    parser.add_argument("--screenshots", action="store_true",
                        help="take before and after screenshots of the changed pages")
    parser.add_argument("--max-screenshots", type=int, default=12, metavar="N",
                        help="most pages to screenshot (default: 12)")
    parser.add_argument("--stylesheet-sample", type=int, default=3, metavar="N",
                        help="pages to screenshot for each changed stylesheet (default: 3)")
    parser.add_argument("--page", action="append", default=[], metavar="URL_PATH",
                        help="also screenshot this page, for example conf/portland/2027/tickets "
                        "(repeatable)")
    parser.add_argument("--scale", type=float, default=2,
                        help="device pixel ratio of the screenshots (default: 2)")
    parser.add_argument("--image-base-url", default="", metavar="URL",
                        help="prefix for the image links in report.md, for pasting into a pull request")
    parser.add_argument("--jobs", default="auto", help="Sphinx parallel jobs (default: auto)")
    parser.add_argument("--no-cache", action="store_true", help="rebuild refs built earlier today")
    parser.add_argument("--cache-dir", type=Path, help=f"worktrees and builds (default: {default_cache()})")
    parser.add_argument("--keep-builds", type=int, default=6, metavar="N",
                        help="cached builds to keep (default: 6)")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    if argv[:1] == ["--run-sphinx"]:
        return run_sphinx(argv[1:])
    args = parse_args(argv)
    repo = Path(git(Path.cwd(), "rev-parse", "--show-toplevel"))
    cache = (args.cache_dir or default_cache()).resolve()
    out = (args.out or repo / "docs" / "_build" / "page-compare").resolve()
    scopes = [p.strip("/") for p in args.path]
    fast = bool(scopes) and not args.full_build

    try:
        # Two builds at once is about a third faster than one after the other.
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            refs = [args.before, args.after]
            same_commit = args.after is not None and len(
                {git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}") for ref in refs}) == 1
            futures = [
                pool.submit(build, repo, ref, cache, scopes, fast, args.jobs, not args.no_cache)
                for ref in (refs[:1] if same_commit else refs)
            ]
            before, after = (futures[0].result(), futures[-1].result())
        for built in (before, after):
            if built.cached:
                print(f"Using today's build of {built.label}.")
            os.utime(built.html.parent)
        result = compare_builds(before.html, after.html, scopes,
                                checkouts=(before.checkout, after.checkout))
    except CompareError as error:
        print(f"error: {error}", file=sys.stderr)
        return EXIT_FAILED

    shots: list[dict] = []
    if args.screenshots:
        targets = screenshot_targets(result, args.max_screenshots, args.stylesheet_sample, args.page)
        if targets:
            try:
                import compare_pages_screenshots
            except ImportError:
                sys.path.insert(0, str(SCRIPT.parent))
                import compare_pages_screenshots
            try:
                shots = compare_pages_screenshots.take(
                    before.html, after.html, targets, out / "screenshots", args.scale)
            except compare_pages_screenshots.ScreenshotError as error:
                print(f"error: {error}", file=sys.stderr)
                return EXIT_FAILED

    write_reports(out, result, before, after, shots, args.image_base_url)
    prune_cache(cache, args.keep_builds)

    print()
    for line in summary_lines(result, before, after):
        print(line)
    for number, group in enumerate(result.groups[:8], 1):
        kind = "text" if group.text_changed else "markup"
        print(f"  {number}. {_plural(len(group.pages), 'page')} ({kind}): "
              f"{summarize_pages(group.pages)}")
    if len(result.groups) > 8:
        print(f"  and {len(result.groups) - 8} more changes")
    different = [s for s in shots if s["status"] in ("changed", "added")]
    if shots:
        print(f"Screenshots: {len(different)} of {len(shots)} show a difference")
    print(f"\nReport: {out / 'report.md'}")
    return exit_code(result, before, after, args.exit_code)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
