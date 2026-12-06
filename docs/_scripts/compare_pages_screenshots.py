"""Before and after screenshots for compare_pages.py.

Kept apart from compare_pages.py so that comparing pages needs nothing
beyond the site's own dependencies. This part needs Playwright:

    uv sync --group screenshots
    uv run playwright install chromium

Set PAGE_COMPARE_CHROMIUM to the path of a Chromium or Chrome binary to use
that one instead of Playwright's own.

Each page is loaded from both builds at desktop and phone width. When the two
screenshots are the same image, nothing is kept. Otherwise the folder gets:

    <page>.<viewport>.before.png    the whole page before
    <page>.<viewport>.after.png     the whole page after
    <page>.<viewport>.compare.png   the part that changed, side by side
"""

from __future__ import annotations

import functools
import http.server
import os
import threading
from pathlib import Path

VIEWPORTS = {
    "desktop": {"width": 1280, "height": 800, "mobile": False},
    "phone": {"width": 390, "height": 844, "mobile": True},
}

# Third-party content that changes from one load to the next, or that the
# page doesn't need to look right. Blocked so two loads of one page match.
BLOCKED_HOSTS = (
    "simpleanalyticscdn.com",
    "ethicalads.io",
    "google-analytics.com",
    "googletagmanager.com",
    "youtube.com",
    "youtube-nocookie.com",
    "ytimg.com",
    "vimeo.com",
    "twitter.com",
    "flickr.com",
)

# Stops animations and hides the text cursor, so a screenshot doesn't depend
# on when it was taken.
STEADY_CSS = """
*, *::before, *::after {
  animation: none !important;
  transition: none !important;
  caret-color: transparent !important;
  scroll-behavior: auto !important;
}
"""

# Loads lazy images by scrolling through the page, then returns to the top.
SCROLL_THROUGH = """
async () => {
  const step = window.innerHeight;
  for (let y = 0; y < document.documentElement.scrollHeight; y += step) {
    window.scrollTo(0, y);
    await new Promise(r => setTimeout(r, 40));
  }
  window.scrollTo(0, 0);
  if (document.fonts && document.fonts.ready) { await document.fonts.ready; }
  await Promise.all(Array.from(document.images).filter(i => !i.complete).map(
    i => new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 3000); })));
}
"""

# Finds the rows at the top and bottom that the two screenshots share, and
# lays out what is between them side by side. Runs in the browser, which
# already decodes PNGs, so the script needs no imaging library.
COMPARE_PAGE = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
body { margin: 0; padding: 16px; background: #fff; font: 600 15px system-ui, sans-serif; color: #132530; }
.pair { display: flex; gap: 16px; align-items: flex-start; }
.side { flex: none; }
.label { padding: 0 0 8px; }
.note { font-weight: 400; color: #555; }
canvas { display: block; border: 1px solid #b8c0c4; }
</style></head><body>
<div class="pair">
  <div class="side"><div class="label">Before <span class="note" id="nb"></span></div><canvas id="cb"></canvas></div>
  <div class="side"><div class="label">After <span class="note" id="na"></span></div><canvas id="ca"></canvas></div>
</div>
<script>
async function load(src) {
  const image = new Image();
  image.src = src;
  await image.decode();
  return image;
}
function rows(image, y, count, scratch) {
  const context = scratch.getContext('2d', {willReadFrequently: true});
  context.clearRect(0, 0, scratch.width, scratch.height);
  context.drawImage(image, 0, y, image.width, count, 0, 0, image.width, count);
  return context.getImageData(0, 0, image.width, count).data;
}
// A row matches when at most a few pixels differ: content that moves by a
// fraction of a pixel is drawn with slightly different edges.
function sameRow(a, b, row, width) {
  const start = row * width * 4, end = start + width * 4;
  let different = 0;
  for (let i = start; i < end; i += 4) {
    if (a[i] !== b[i] || a[i + 1] !== b[i + 1] || a[i + 2] !== b[i + 2]) {
      if (++different > 4) return false;
    }
  }
  return true;
}
async function compare(beforeSrc, afterSrc, cssWidth, pad, minHeight) {
  const before = await load(beforeSrc), after = await load(afterSrc);
  let top = 0, bottom = 0;
  const shortest = Math.min(before.height, after.height);
  if (before.width === after.width) {
    const strip = 256, width = before.width;
    const scratch = document.createElement('canvas');
    scratch.width = width; scratch.height = strip;
    scan: for (let y = 0; y < shortest; y += strip) {
      const count = Math.min(strip, shortest - y);
      const a = rows(before, y, count, scratch).slice(), b = rows(after, y, count, scratch);
      for (let r = 0; r < count; r++) {
        if (!sameRow(a, b, r, width)) break scan;
        top++;
      }
    }
    scan: for (let done = 0; done < shortest - top; done += strip) {
      const count = Math.min(strip, shortest - top - done);
      const a = rows(before, before.height - done - count, count, scratch).slice();
      const b = rows(after, after.height - done - count, count, scratch);
      for (let r = count - 1; r >= 0; r--) {
        if (!sameRow(a, b, r, width)) break scan;
        bottom++;
      }
    }
  }
  const scale = before.width / cssWidth;
  const draw = (image, id, noteId) => {
    let from = Math.max(0, top - pad), to = Math.min(image.height, image.height - bottom + pad);
    if (to - from < minHeight) {
      const extra = minHeight - (to - from);
      from = Math.max(0, from - Math.floor(extra / 2));
      to = Math.min(image.height, from + minHeight);
    }
    const canvas = document.getElementById(id);
    canvas.width = image.width; canvas.height = to - from;
    canvas.style.width = cssWidth + 'px';
    canvas.style.height = ((to - from) / scale) + 'px';
    canvas.getContext('2d').drawImage(image, 0, from, image.width, to - from, 0, 0, image.width, to - from);
    if (from > 0 || to < image.height) {
      document.getElementById(noteId).textContent =
        '(the part that changed, ' + Math.round(from / scale) + ' to ' + Math.round(to / scale) +
        ' of ' + Math.round(image.height / scale) + 'px)';
    }
  };
  draw(before, 'cb', 'nb');
  draw(after, 'ca', 'na');
  return {top, bottom};
}
</script></body></html>
"""


class ScreenshotError(Exception):
    """Screenshots could not be taken at all."""


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(directory: Path) -> tuple[http.server.ThreadingHTTPServer, str]:
    """Serve a folder on a free local port, as the site expects root-relative URLs."""
    handler = functools.partial(_QuietHandler, directory=str(directory))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


def slug(page: str) -> str:
    """``conf/x/index.html`` as the file name ``conf_x``."""
    name = page[: -len("index.html")] if page.endswith("index.html") else page
    return name.strip("/").replace("/", "_") or "home"


def _blocked(url: str) -> bool:
    host = url.split("/")[2] if "://" in url else ""
    return any(host == h or host.endswith("." + h) for h in BLOCKED_HOSTS)


def _shoot(context, url: str) -> bytes:
    page = context.new_page()
    try:
        response = page.goto(url, wait_until="load", timeout=45_000)
        if response is None or not response.ok:
            raise RuntimeError(f"{url} answered {response.status if response else 'nothing'}")
        page.add_style_tag(content=STEADY_CSS)
        page.evaluate(SCROLL_THROUGH)
        try:
            page.wait_for_load_state("networkidle", timeout=8_000)
        except Exception:
            pass
        return page.screenshot(full_page=True, animations="disabled")
    finally:
        page.close()


def take(before_html: Path, after_html: Path, targets: list[tuple[str, str]],
         out: Path, scale: float = 2, log=print) -> list[dict]:
    """Screenshot each target page in both builds; keep the ones that differ."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        raise ScreenshotError(
            "--screenshots needs Playwright. Install it with:\n"
            "    uv sync --group screenshots\n"
            "    uv run playwright install chromium") from None

    if out.exists():
        for old in out.glob("*.png"):
            old.unlink()
    out.mkdir(parents=True, exist_ok=True)
    servers = [serve(before_html), serve(after_html), serve(out)]
    (before_server, before_url), (after_server, after_url), (out_server, out_url) = servers
    launch: dict = {}
    if os.environ.get("PAGE_COMPARE_CHROMIUM"):
        launch["executable_path"] = os.environ["PAGE_COMPARE_CHROMIUM"]
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if proxy:
        # The pages come from local servers; only their third-party assets
        # (fonts, UIkit) go through the proxy. Playwright otherwise sends
        # local requests through it as well.
        launch["proxy"] = {"server": proxy, "bypass": "127.0.0.1,localhost"}
        os.environ.setdefault("PLAYWRIGHT_DISABLE_FORCED_CHROMIUM_PROXIED_LOOPBACK", "1")

    shots: list[dict] = []
    try:
        with sync_playwright() as playwright:
            try:
                browser = playwright.chromium.launch(**launch)
            except Exception as error:
                raise ScreenshotError(
                    f"Could not start Chromium: {str(error).splitlines()[0]}\n"
                    "Run `uv run playwright install chromium`, or set "
                    "PAGE_COMPARE_CHROMIUM to a Chromium binary.") from None
            for viewport, size in VIEWPORTS.items():
                context = browser.new_context(
                    viewport={"width": size["width"], "height": size["height"]},
                    device_scale_factor=scale, is_mobile=size["mobile"],
                    has_touch=size["mobile"], reduced_motion="reduce")
                context.route(lambda url: _blocked(url), lambda route: route.abort())
                # The side-by-side image is as wide as two screenshots, so the
                # desktop one is drawn at 1x to stay a size that can be attached.
                compare_scale = 1 if size["width"] >= 1000 else scale
                compare_context = browser.new_context(
                    viewport={"width": size["width"] * 2 + 50, "height": 600},
                    device_scale_factor=compare_scale)
                compare_context.route(
                    f"{out_url}/__compare__",
                    lambda route: route.fulfill(content_type="text/html", body=COMPARE_PAGE))
                for page, reason in targets:
                    shot = {"page": page, "viewport": viewport, "reason": reason}
                    shots.append(shot)
                    path = page[: -len("index.html")] if page.endswith("index.html") else page
                    name = f"{slug(page)}.{viewport}"
                    try:
                        has_before = (before_html / page).is_file()
                        has_after = (after_html / page).is_file()
                        before = _shoot(context, f"{before_url}/{path}") if has_before else None
                        after = _shoot(context, f"{after_url}/{path}") if has_after else None
                    except Exception as error:
                        shot.update(status="failed", error=str(error).splitlines()[0])
                        log(f"  {path or '/'} ({viewport}): failed")
                        continue
                    if before is not None and before == after:
                        shot["status"] = "same"
                        continue
                    shot["status"] = "changed" if before and after else (
                        "added" if after else "removed")
                    if before:
                        (out / f"{name}.before.png").write_bytes(before)
                        shot["before"] = f"screenshots/{name}.before.png"
                    if after:
                        (out / f"{name}.after.png").write_bytes(after)
                        shot["after"] = f"screenshots/{name}.after.png"
                    if before and after:
                        try:
                            compare_page = compare_context.new_page()
                            compare_page.goto(f"{out_url}/__compare__")
                            compare_page.evaluate(
                                "args => compare(...args)",
                                [f"{name}.before.png", f"{name}.after.png", size["width"],
                                 int(100 * scale), int(240 * scale)])
                            compare_page.screenshot(
                                path=str(out / f"{name}.compare.png"), full_page=True)
                            compare_page.close()
                            shot["compare"] = f"screenshots/{name}.compare.png"
                        except Exception as error:
                            shot["compare_error"] = str(error).splitlines()[0]
                    log(f"  {path or '/'} ({viewport}): {shot['status']}")
                context.close()
                compare_context.close()
            browser.close()
    finally:
        for server, _ in servers:
            server.shutdown()
    return shots
