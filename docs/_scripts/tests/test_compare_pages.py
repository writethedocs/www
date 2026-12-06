"""Tests for compare_pages.py: what counts as noise, and how changes are reported.

Run from the repository root:

    uv run python -m unittest discover -s docs/_scripts/tests -v
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import compare_pages as cp  # noqa: E402
import compare_pages_screenshots as shots  # noqa: E402


def page(body: str, head: str = "") -> str:
    return f"<!DOCTYPE html><html><head><title>T</title>{head}</head><body>{body}</body></html>"


def same(a: str, b: str, **kwargs) -> bool:
    return cp.normalize_html(a, **kwargs) == cp.normalize_html(b, **kwargs)


class NormalizeTests(unittest.TestCase):
    def test_whitespace_between_and_inside_tags_is_noise(self):
        a = page("<div><p>Hello   world</p><p>Two</p></div>")
        b = page("<div>\n\n    <p>\n  Hello\nworld\n</p>\n<p>Two</p>\n</div>\n")
        self.assertTrue(same(a, b))

    def test_text_change_is_kept(self):
        self.assertFalse(same(page("<p>Tickets are on sale</p>"), page("<p>Tickets are sold out</p>")))

    def test_comments_are_noise(self):
        self.assertTrue(same(page("<p>One</p><!-- built at 12:00 --><p>Two</p>"),
                             page("<p>One</p><p>Two</p>")))

    def test_text_after_a_comment_is_kept(self):
        outline = cp.normalize_html(page("<p>One<!-- note -->Two</p>"))
        self.assertTrue(any("Two" in line for line in outline))

    def test_attribute_and_class_order_are_noise(self):
        self.assertTrue(same(page('<a class="b a" href="/x/" title="t">x</a>'),
                             page('<a title="t" href="/x/" class="a  b">x</a>')))

    def test_attribute_change_is_kept(self):
        self.assertFalse(same(page('<a href="/x/">x</a>'), page('<a href="/y/">x</a>')))
        self.assertFalse(same(page('<div class="a">x</div>'), page('<div class="a b">x</div>')))

    def test_cache_buster_is_noise(self):
        a = page("", '<link rel="stylesheet" href="_static/basic.css?v=b08954a9">')
        b = page("", '<link rel="stylesheet" href="_static/basic.css?v=0f3c1d22">')
        self.assertTrue(same(a, b))
        self.assertEqual(cp.normalize_url("x.js?v=12ab34cd"), "x.js")
        self.assertEqual(cp.normalize_url("/tickets/?ref=home"), "/tickets/?ref=home")

    def test_stylesheet_rename_is_kept(self):
        a = page("", '<link rel="stylesheet" href="_static/main-2026.min.css?v=1234abcd">')
        b = page("", '<link rel="stylesheet" href="_static/main-2027.min.css?v=1234abcd">')
        self.assertFalse(same(a, b))

    def test_renumbered_image_is_the_same_image(self):
        a = cp.normalize_html(page('<img src="../_images/volunteer.jpg">'),
                              {"_images/volunteer.jpg": "aaa"})
        b = cp.normalize_html(page('<img src="../_images/volunteer1.jpg">'),
                              {"_images/volunteer1.jpg": "aaa"})
        self.assertEqual(a, b)

    def test_renumbered_image_in_default_alt_text(self):
        a = cp.normalize_html(page('<img alt="../_images/day.jpg" src="../_images/day.jpg">'),
                              {"_images/day.jpg": "aaa"})
        b = cp.normalize_html(page('<img alt="../_images/day1.jpg" src="../_images/day1.jpg">'),
                              {"_images/day1.jpg": "aaa"})
        self.assertEqual(a, b)

    def test_image_with_new_content_is_a_change(self):
        a = cp.normalize_html(page('<img src="../_images/volunteer.jpg">'),
                              {"_images/volunteer.jpg": "aaa"})
        b = cp.normalize_html(page('<img src="../_images/volunteer.jpg">'),
                              {"_images/volunteer.jpg": "bbb"})
        self.assertNotEqual(a, b)

    def test_image_in_style_attribute(self):
        a = cp.normalize_html(page('<div style="background-image: url(../_images/a.jpg);"></div>'),
                              {"_images/a.jpg": "aaa"})
        b = cp.normalize_html(page('<div style="background-image: url(../_images/a2.jpg);"></div>'),
                              {"_images/a2.jpg": "aaa"})
        self.assertEqual(a, b)

    def test_generated_ids_are_noise(self):
        a = page('<a href="#id7">x</a><section id="id7"><h2>What</h2></section>')
        b = page('<a href="#id9">x</a><section id="id9"><h2>What</h2></section>')
        self.assertTrue(same(a, b))

    def test_named_ids_are_kept(self):
        self.assertFalse(same(page('<section id="tickets"></section>'),
                              page('<section id="pricing"></section>')))
        self.assertFalse(same(page('<a href="#idea">x</a>'), page('<a href="#ideal">x</a>')))

    def test_preformatted_text_keeps_its_whitespace(self):
        self.assertFalse(same(page("<pre>a\n  b</pre>"), page("<pre>a\nb</pre>")))

    def test_script_lines_ignore_indentation(self):
        self.assertTrue(same(page("<script>\n  var a = 1;\n</script>"),
                             page("<script>var a = 1;</script>")))
        self.assertFalse(same(page("<script>var a = 1;</script>"),
                              page("<script>var a = 2;</script>")))

    def test_checkout_path_is_noise(self):
        a = cp.normalize_html(page("<p>System Message: /tmp/wt/aaa/docs/x.rst, line 3</p>"),
                              checkout="/tmp/wt/aaa")
        b = cp.normalize_html(page("<p>System Message: /tmp/wt/bbb/docs/x.rst, line 3</p>"),
                              checkout="/tmp/wt/bbb")
        self.assertEqual(a, b)

    def test_long_text_is_wrapped_so_diffs_stay_local(self):
        outline = cp.normalize_html(page("<p>" + "word " * 100 + "</p>"))
        self.assertTrue(all(len(line) < 130 for line in outline))

    def test_empty_page(self):
        self.assertEqual(cp.normalize_html(b""), [])

    def test_non_ascii_text(self):
        outline = cp.normalize_html(page("<p>Martha’s café</p>").encode("utf-8"))
        self.assertTrue(any("Martha’s café" in line for line in outline))


class FeedAndSitemapTests(unittest.TestCase):
    FEED = (b"<feed><updated>2026-12-06T14:12:22+00:00</updated>"
            b"<entry><updated>2026-11-01T00:00:00+00:00</updated></entry></feed>")

    def test_feed_build_time_is_noise(self):
        other = self.FEED.replace(b"14:12:22", b"15:00:01")
        self.assertEqual(cp.normalize_feed(self.FEED), cp.normalize_feed(other))

    def test_feed_entry_date_is_kept(self):
        other = self.FEED.replace(b"2026-11-01", b"2026-11-02")
        self.assertNotEqual(cp.normalize_feed(self.FEED), cp.normalize_feed(other))

    def test_renumbered_image_in_feed_is_noise(self):
        a = b"<feed><entry>&lt;img src=&quot;https://x/_images/day.jpg&quot;&gt;</entry></feed>"
        b = b"<feed><entry>&lt;img src=&quot;https://x/_images/day1.jpg&quot;&gt;</entry></feed>"
        self.assertEqual(cp.normalize_feed(a, "", {"_images/day.jpg": "aaa"}),
                         cp.normalize_feed(b, "", {"_images/day1.jpg": "aaa"}))

    def test_sitemap_order_is_noise(self):
        a = b"<urlset><url><loc>https://x/a/</loc></url><url><loc>https://x/b/</loc></url></urlset>"
        b = b"<urlset><url><loc>https://x/b/</loc></url><url><loc>https://x/a/</loc></url></urlset>"
        self.assertEqual(cp.sitemap_urls(a), cp.sitemap_urls(b))


class DiffTests(unittest.TestCase):
    def change(self, a: str, b: str, path: str = "x/index.html"):
        return cp.diff_outlines(cp.normalize_html(a), cp.normalize_html(b), path)

    def test_identical_pages_have_no_change(self):
        self.assertIsNone(self.change(page("<p>a</p>"), page("<p>a</p>")))

    def test_text_and_markup_changes_are_told_apart(self):
        self.assertTrue(self.change(page("<p>a</p>"), page("<p>b</p>")).text_changed)
        self.assertFalse(self.change(page('<p class="x">a</p>'), page('<p class="y">a</p>')).text_changed)

    def test_same_change_on_many_pages_is_one_group(self):
        changes = []
        for name in ("a", "b", "c"):
            before = page(f"<h1>{name}</h1><p>{name} text</p><footer><p>Old footer</p></footer>")
            after = page(f"<h1>{name}</h1><p>{name} text</p><footer><p>New footer</p></footer>")
            changes.append(self.change(before, after, f"{name}/index.html"))
        groups = cp.group_changes(changes)
        self.assertEqual(len(groups), 1)
        self.assertEqual(len(groups[0].pages), 3)

    def test_same_change_at_a_different_depth_is_one_group(self):
        one = self.change(page("<footer><p>Old</p></footer>"), page("<footer><p>New</p></footer>"), "a")
        two = self.change(page("<div><div><footer><p>Old</p></footer></div></div>"),
                          page("<div><div><footer><p>New</p></footer></div></div>"), "b")
        self.assertEqual(len(cp.group_changes([one, two])), 1)

    def test_same_change_with_deeper_relative_links_is_one_group(self):
        one = self.change(page('<nav><a href="../cfp/">Speak</a></nav>'),
                          page('<nav><a href="../cfp/">Submit a talk</a></nav>'), "a")
        two = self.change(page('<nav><a href="../../cfp/">Speak</a></nav>'),
                          page('<nav><a href="../../cfp/">Submit a talk</a></nav>'), "news/b")
        self.assertEqual(len(cp.group_changes([one, two])), 1)

    def test_menu_change_on_the_page_the_menu_links_to_is_the_same_change(self):
        def menu(cfp_link: str, extra: str = "") -> str:
            return page(f'<nav><a href="{cfp_link}">CFP</a><a href="../venue/">Venue</a>{extra}</nav>')
        new = '<a href="../hike/">Hike</a>'
        venue = self.change(menu("../cfp/"), menu("../cfp/", new), "venue")
        tickets = self.change(menu("../cfp/"), menu("../cfp/", new), "tickets")
        cfp = self.change(page('<nav><a href="../venue/">Venue</a><a href="../cfp/">CFP</a></nav>'),
                          page('<nav><a href="../venue/">Venue</a></nav>'), "x")
        own = self.change(page('<nav><a href="../venue/">Venue</a><a href="#">CFP</a></nav>'),
                          page('<nav><a href="../venue/">Venue</a></nav>'), "cfp")
        self.assertEqual(len(cp.group_changes([venue, tickets])), 1)
        groups = cp.group_changes([cfp, own])
        self.assertEqual(len(groups), 1)
        self.assertEqual(sorted(groups[0].pages), ["cfp", "x"])

    def test_same_link_from_another_folder_is_the_same_change(self):
        one = self.change(page('<nav><a href="../sponsors/prospectus/">Old</a></nav>'),
                          page('<nav><a href="../sponsors/prospectus/">New</a></nav>'),
                          "conf/x/venue/index.html")
        two = self.change(page('<nav><a href="../prospectus/">Old</a></nav>'),
                          page('<nav><a href="../prospectus/">New</a></nav>'),
                          "conf/x/sponsors/activations/index.html")
        self.assertEqual(len(cp.group_changes([one, two])), 1)

    def test_absolute_links(self):
        line = '<a href="../cfp/" class="x">'
        self.assertEqual(cp.absolute_links(line, "conf/x/venue/index.html"),
                         '<a href="/conf/x/cfp/" class="x">')
        for kept in ('<a href="#">', '<a href="/a/">', '<a href="https://x.org/a">',
                     '<a href="mailto:a@b.org">', '<a href="#top">'):
            self.assertEqual(cp.absolute_links(kept, "conf/x/index.html"), kept)

    def test_close_changes_are_separate_hunks(self):
        change = self.change(page("<h1>Old</h1><p>same</p><p>old end</p>"),
                             page("<h1>New</h1><p>same</p><p>new end</p>"))
        self.assertEqual(len(change.hunks), 2)

    def test_different_link_targets_are_different_changes(self):
        one = self.change(page('<a href="/a/">Go</a>'), page('<a href="/b/">Go</a>'), "a")
        two = self.change(page('<a href="/a/">Go</a>'), page('<a href="/c/">Go</a>'), "b")
        self.assertEqual(len(cp.group_changes([one, two])), 2)

    def test_page_with_its_own_change_gets_its_own_group(self):
        filler = "".join(f"<p>filler {i}</p>" for i in range(12))
        shared = [
            self.change(page(f"<h1>{n}</h1>{filler}<footer><p>Old</p></footer>"),
                        page(f"<h1>{n}</h1>{filler}<footer><p>New</p></footer>"), n)
            for n in ("a", "b")
        ]
        own = self.change(page(f"<h1>c</h1>{filler}<footer><p>Old</p></footer>"),
                          page(f"<h1>c changed</h1>{filler}<footer><p>New</p></footer>"), "c")
        groups = cp.group_changes(shared + [own])
        self.assertEqual([len(g.pages) for g in groups], [3, 1])

    def test_changes_on_the_same_pages_are_shown_together(self):
        filler = "".join(f"<p>filler {i}</p>" for i in range(12))
        change = self.change(page(f"<h1>Old</h1>{filler}<p>old end</p>"),
                             page(f"<h1>New</h1>{filler}<p>new end</p>"))
        self.assertEqual(len(change.hunks), 2)
        groups = cp.group_changes([change])
        self.assertEqual(len(groups), 1)
        self.assertIn("@@", groups[0].lines)

    def test_dedent_keeps_the_change_column(self):
        self.assertEqual(cp.dedent(["     <p>", "-      old", "+      new"]),
                         [" <p>", "-  old", "+  new"])

    def test_summarize_pages(self):
        pages = [f"conf/portland/2027/p{i}/index.html" for i in range(5)] + ["index.html"]
        summary = cp.summarize_pages(pages)
        self.assertIn("conf/portland/2027/ (5)", summary)
        self.assertEqual(cp.summarize_pages(["a/index.html"]), "a/")


def write(root: Path, files: dict) -> Path:
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, str):
            content = content.encode("utf-8")
        path.write_bytes(content)
    return root


class CompareBuildsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        css = '<link rel="stylesheet" href="../_static/main.css">'
        self.before = write(root / "before", {
            "index.html": page("<p>home</p>"),
            "a/index.html": page("<p>a</p>", css),
            "gone/index.html": page("<p>gone</p>"),
            "conf/x/2027/index.html": page("<p>old</p>"),
            "_static/main.css": "a{}",
            "_static/demo.html": "<p>not a page</p>",
            "_images/p.jpg": b"same picture",
            "_images/q.jpg": b"one", "_images/q1.jpg": b"two",
            "sitemap.xml": "<loc>1</loc><loc>2</loc>",
            "blog/atom.xml": "<feed><updated>1</updated><entry>x</entry></feed>",
            "searchindex.js": "one",
        })
        self.after = write(root / "after", {
            "index.html": page("<p>home</p>\n"),
            "a/index.html": page("<p>a</p>", css),
            "new/index.html": page("<p>new</p>"),
            "conf/x/2027/index.html": page("<p>new</p>"),
            "_static/main.css": "a{color:red}",
            "_static/demo.html": "<p>not a page</p>",
            "_images/p1.jpg": b"same picture",
            "_images/q.jpg": b"two", "_images/q1.jpg": b"one",
            "sitemap.xml": "<loc>2</loc><loc>1</loc>",
            "blog/atom.xml": "<feed><updated>2</updated><entry>x</entry></feed>",
            "searchindex.js": "two",
        })

    def test_whole_site(self):
        result = cp.compare_builds(self.before, self.after)
        self.assertEqual(result.added, ["new/index.html"])
        self.assertEqual(result.removed, ["gone/index.html"])
        self.assertEqual([c.path for c in result.changed], ["conf/x/2027/index.html"])
        self.assertEqual(result.assets_changed, ["_static/main.css"])
        self.assertEqual(result.asset_pages, {"_static/main.css": ["a/index.html"]})
        # The renumbered image, the feed's build time, the sitemap's order
        # and the search index are all noise.
        self.assertEqual(result.assets_added, [])
        self.assertEqual(result.assets_removed, [])
        self.assertEqual(result.other_changed, [])
        self.assertTrue(result.different)

    def test_path_limits_the_comparison(self):
        result = cp.compare_builds(self.before, self.after, ["conf/x/2027"])
        self.assertEqual((result.added, result.removed), ([], []))
        self.assertEqual(len(result.changed), 1)
        self.assertEqual((result.pages_before, result.pages_after), (1, 1))

    def test_identical_builds(self):
        result = cp.compare_builds(self.before, self.before)
        self.assertFalse(result.different)

    def test_reports_are_written(self):
        result = cp.compare_builds(self.before, self.after)
        before = cp.Build("main", "aaa", self.before, [], [])
        after = cp.Build("branch", "bbb", self.after, ["x.rst:3: WARNING: broken"], [])
        out = Path(self.tmp.name) / "out"
        cp.write_reports(out, result, before, after, [])
        report = (out / "report.md").read_text()
        self.assertIn("## Pages added (1)", report)
        self.assertIn("`new/`", report)
        self.assertIn("-    old", report)
        self.assertIn("WARNING: broken", report)
        self.assertTrue((out / "diffs/conf/x/2027/index.html.diff").is_file())
        self.assertTrue((out / "report.json").is_file())
        self.assertIn("<h1>", (out / "index.html").read_text())


class ExitCodeTests(unittest.TestCase):
    def builds(self, warnings_before=(), warnings_after=(), dropped=()):
        return (cp.Build("a", "a", Path("."), list(warnings_before), []),
                cp.Build("b", "b", Path("."), list(warnings_after), list(dropped)))

    def test_no_difference(self):
        self.assertEqual(cp.exit_code(cp.Comparison([]), *self.builds(), strict=True), cp.EXIT_OK)

    def test_difference_only_fails_when_asked(self):
        result = cp.Comparison([], added=["x/index.html"])
        self.assertEqual(cp.exit_code(result, *self.builds(), strict=False), cp.EXIT_OK)
        self.assertEqual(cp.exit_code(result, *self.builds(), strict=True), cp.EXIT_DIFFERENT)

    def test_dropped_pages_and_new_warnings_are_broken(self):
        result = cp.Comparison([])
        self.assertEqual(cp.exit_code(result, *self.builds(dropped=["x"]), strict=False),
                         cp.EXIT_BROKEN)
        self.assertEqual(cp.exit_code(result, *self.builds(warnings_after=["w"]), strict=False),
                         cp.EXIT_BROKEN)

    def test_warning_already_on_before_is_not_new(self):
        builds = self.builds(warnings_before=["w"], warnings_after=["w"])
        self.assertEqual(cp.new_warnings(*builds), [])
        self.assertEqual(cp.exit_code(cp.Comparison([]), *builds, strict=False), cp.EXIT_OK)


class BuildHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_dropped_pages(self):
        doctrees = write(self.root / "doctrees", {
            "index.doctree": "", "a.doctree": "", "conf/index.doctree": "", "conf/b.doctree": ""})
        html_dir = write(self.root / "html", {
            "index.html": "", "a/index.html": "", "conf/index.html": ""})
        self.assertEqual(cp.dropped_pages(doctrees, html_dir, [], False), ["conf/b"])
        self.assertEqual(cp.dropped_pages(doctrees, html_dir, ["a"], True), [])
        self.assertEqual(cp.dropped_pages(doctrees, html_dir, ["conf"], True), ["conf/b"])

    def test_source_files(self):
        docs = write(self.root / "docs", {
            "conf/x/2027/index.md": "", "conf/x/2027/news/a.rst": "", "conf/x/2027/pic.png": "",
            "conf/x/2026/index.md": "", "about.md": ""})
        found = cp.source_files(docs, ["conf/x/2027"])
        self.assertEqual([Path(f).name for f in found], ["index.md", "a.rst"])
        self.assertEqual([Path(f).name for f in cp.source_files(docs, ["about"])], ["about.md"])
        self.assertEqual(cp.source_files(docs, ["conf/x/2030"]), [])

    def test_read_warnings_drops_the_checkout_path_and_the_partial_build_notice(self):
        docs = self.root / "docs"
        log = self.root / "warnings.txt"
        log.write_text(f"{docs}/a.rst:3: WARNING: broken\n"
                       "WARNING: search index couldn't be loaded, but not all documents\n")
        self.assertEqual(cp.read_warnings(log, docs), ["a.rst:3: WARNING: broken"])

    def test_page_url(self):
        self.assertEqual(cp.page_url("index.html"), "/")
        self.assertEqual(cp.page_url("conf/x/index.html"), "conf/x/")

    def test_in_scope_matches_whole_path_parts(self):
        self.assertTrue(cp.in_scope("conf/x/2027/index.html", ["conf/x/2027"]))
        self.assertFalse(cp.in_scope("conf/x/20270/index.html", ["conf/x/2027"]))


class PinnedRandomTests(unittest.TestCase):
    class Context(dict):
        environment = None

    def test_choice_is_stable_and_depends_on_the_page(self):
        photos = [f"photo-{i}.jpg" for i in range(20)]
        one = self.Context(pagename="conf/a")
        picks = {cp.pinned_random(one, photos) for _ in range(5)}
        self.assertEqual(len(picks), 1)
        others = {cp.pinned_random(self.Context(pagename=f"conf/{i}"), photos) for i in range(30)}
        self.assertGreater(len(others), 1)


class ScreenshotTargetTests(unittest.TestCase):
    def test_one_page_for_each_change_then_new_pages_then_stylesheets(self):
        result = cp.Comparison([])
        result.groups = [
            cp.ChangeGroup("1", [], True, [f"conf/{i}/index.html" for i in range(50)]),
            cp.ChangeGroup("2", [], True, ["conf/0/index.html", "other/index.html"]),
            cp.ChangeGroup("3", [], False, ["solo/index.html"]),
        ]
        result.added = ["new/index.html"]
        result.asset_pages = {"_static/main.css": ["deep/er/index.html", "index.html"],
                              "_static/app.js": ["js/index.html"]}
        targets = cp.screenshot_targets(result, 10, 1, ["conf/portland/2027/tickets/"])
        self.assertEqual(targets, [
            ("conf/portland/2027/tickets/index.html", "asked for"),
            ("conf/0/index.html", "changed"),
            ("solo/index.html", "changed"),
            ("new/index.html", "added"),
            ("index.html", "loads _static/main.css"),
        ])

    def test_limit(self):
        result = cp.Comparison([])
        result.added = [f"n{i}/index.html" for i in range(30)]
        self.assertEqual(len(cp.screenshot_targets(result, 5, 3)), 5)

    def test_slug(self):
        self.assertEqual(shots.slug("index.html"), "home")
        self.assertEqual(shots.slug("conf/portland/2027/tickets/index.html"),
                         "conf_portland_2027_tickets")

    def test_blocked_hosts(self):
        self.assertTrue(shots._blocked("https://www.youtube.com/embed/x"))
        self.assertFalse(shots._blocked("https://cdnjs.cloudflare.com/uikit.css"))
        self.assertFalse(shots._blocked("http://127.0.0.1:8000/"))


if __name__ == "__main__":
    unittest.main()
