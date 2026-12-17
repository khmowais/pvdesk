#!/usr/bin/env python3
"""Pre-deploy audit for the generated PVDesk static site.

Checks metadata, structured data, internal links, anchors, accessibility
basics, generated SEO/AEO files and design-system hygiene. Standard library
only; run after ``python3 tools/build.py``.

Usage:
    python3 tools/audit.py
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blog_lib  # noqa: E402
import build  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = build.SITE

errors: list[str] = []
warnings: list[str] = []


def error(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def text_of(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def audit() -> None:
    posts = blog_lib.load_posts()
    page_slugs = [page["slug"] for page in build.PAGES]
    post_slugs = [f"{post['slug']}.html" for post in posts]
    all_html = sorted(path.name for path in ROOT.glob("*.html"))
    expected_html = sorted(set(page_slugs) | set(post_slugs))
    if set(all_html) != set(expected_html):
        extra = sorted(set(all_html) - set(expected_html))
        missing = sorted(set(expected_html) - set(all_html))
        if missing:
            error(f"missing generated pages: {missing[:5]}")
        if extra:
            warn(f"html files not in build manifest: {extra[:5]}")

    titles: dict[str, str] = {}
    descriptions: dict[str, str] = {}
    ids_by_file: dict[str, set[str]] = {}
    links_by_file: dict[str, list[str]] = {}
    files_data: dict[str, str] = {}

    for name in expected_html:
        path = ROOT / name
        if not path.exists():
            error(f"{name}: file missing")
            continue
        html = path.read_text(encoding="utf-8")
        files_data[name] = html

        title_match = re.search(r"<title>(.*?)</title>", html, re.S)
        desc_match = re.search(r'<meta name="description" content="([^"]*)"', html)
        title = title_match.group(1).strip() if title_match else ""
        desc = desc_match.group(1) if desc_match else ""
        if not title:
            error(f"{name}: missing title")
        if not desc:
            error(f"{name}: missing meta description")
        if title in titles:
            error(f"{name}: duplicate title with {titles[title]}")
        titles[title] = name
        if desc in descriptions:
            error(f"{name}: duplicate description with {descriptions[desc]}")
        descriptions[desc] = name

        if len(title) > 72:
            warn(f"{name}: title is {len(title)} chars")
        if len(desc) > 160:
            warn(f"{name}: description is {len(desc)} chars")
        if len(desc) < 60:
            warn(f"{name}: description is short ({len(desc)} chars)")

        if '<html lang="en">' not in html:
            error(f"{name}: missing lang attribute")
        if 'name="viewport"' not in html:
            error(f"{name}: missing viewport meta")
        if 'id="main-content"' not in html:
            error(f"{name}: missing main landmark")
        if 'class="skip-link"' not in html:
            error(f"{name}: missing skip link")
        if 'rel="canonical"' not in html:
            error(f"{name}: missing canonical")
        if 'name="robots"' not in html:
            error(f"{name}: missing robots meta")

        # one H1
        h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.S)
        if len(h1s) != 1:
            error(f"{name}: expected 1 <h1>, found {len(h1s)}")

        # duplicate ids
        ids = re.findall(r'\sid="([^"]+)"', html)
        counts = Counter(ids)
        dups = [key for key, value in counts.items() if value > 1]
        if dups:
            error(f"{name}: duplicate ids {dups[:5]}")
        ids_by_file[name] = set(ids)

        # images need alt + explicit dimensions
        for tag in re.findall(r"<img\b[^>]*>", html):
            if "alt=" not in tag:
                error(f"{name}: img without alt: {tag[:80]}")
            if "width=" not in tag or "height=" not in tag:
                warn(f"{name}: img without width/height: {tag[:80]}")

        # links and local files
        target_links: list[str] = []
        for match in re.finditer(r'(?:href|src)="([^"]+)"', html):
            url = match.group(1)
            if url.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "#")):
                continue
            target, _, fragment = url.partition("#")
            base = target.split("?")[0]
            if base and not (ROOT / base).exists():
                error(f"{name}: missing local target {url}")
            if fragment:
                target_links.append(url)
        links_by_file[name] = target_links
        # same-page anchors
        for anchor in re.findall(r'href="#([^"]+)"', html):
            if anchor not in ids_by_file[name]:
                error(f"{name}: missing in-page anchor #{anchor}")

        # JSON-LD
        blocks = re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, re.S)
        types: list[str] = []
        schema_text = ""
        for block in blocks:
            try:
                data = json.loads(block)
            except json.JSONDecodeError as exc:
                error(f"{name}: invalid JSON-LD ({exc})")
                continue
            schema_text += json.dumps(data)
            graph = data.get("@graph", [data] if isinstance(data, dict) else [])
            for node in graph:
                if isinstance(node, dict):
                    types.append(str(node.get("@type", "")))
        for required in ("Organization", "WebSite"):
            if required not in types:
                error(f"{name}: JSON-LD missing sitewide {required}")
        if name != "index.html" and "BreadcrumbList" not in types:
            error(f"{name}: JSON-LD missing BreadcrumbList")
        if "404.html" in name:
            if 'content="noindex' not in html:
                error(f"{name}: 404 page should be noindex")
        elif name in post_slugs:
            if "BlogPosting" not in types:
                error(f"{name}: blog post missing BlogPosting schema")
            if "mainEntityOfPage" not in schema_text:
                error(f"{name}: blog post schema missing mainEntityOfPage")
        if name == "solar-glossary.html":
            if "DefinedTermSet" not in types:
                error(f"{name}: glossary missing DefinedTermSet schema")
        if name in ("load-calculator.html", "pv-sizing-calculator.html", "battery-calculator.html"):
            if "WebApplication" not in types:
                error(f"{name}: calculator missing WebApplication schema")

        # Design-system hygiene / no stale template artifacts
        for forbidden in (
            "wow ",
            "data-wow",
            "fonts.googleapis",
            "jquery-3.4.1",
            "lib/animate",
            "rounded-0",
            "<!--BLOG_",
            'id="spinner"',
        ):
            if forbidden in html:
                error(f"{name}: stale artifact {forbidden!r}")
        if "<!--HEAD-->" in html or "<!--HEAD " in html or "<!--HOME_BLOG" in html:
            error(f"{name}: unprocessed build marker")

        # local CSS/font references in head
        if 'href="css/style.css"' not in html or 'rel="preload"' not in html:
            error(f"{name}: missing design-system stylesheet/font preload")

    # Cross-page fragment anchors
    for name, targets in links_by_file.items():
        for url in targets:
            target, _, fragment = url.partition("#")
            base = target.split("?")[0]
            if base and base.endswith(".html") and fragment in ids_by_file:
                if fragment not in ids_by_file[base]:
                    error(f"{name}: link to missing anchor {url}")

    # Blog index + home notes
    blog_index = files_data.get("blog.html", "")
    cards = len(re.findall(r'class="col-lg-4 col-md-6 blog-item"', blog_index))
    if cards != len(posts):
        error(f"blog.html: {cards} cards for {len(posts)} posts")
    home_html = files_data.get("index.html", "")
    if len(re.findall(r'class="home-note"', home_html)) != 3:
        error("index.html: expected 3 home-note blog teasers")
    if "<!--BLOG_COUNT-->" in home_html:
        error("index.html: unprocessed blog count")

    # Required root files
    for required_file in ("CNAME", ".nojekyll", "robots.txt", "sitemap.xml", "feed.xml", "llms.txt", "ads.txt"):
        if not (ROOT / required_file).exists():
            error(f"missing required file: {required_file}")

    # Sitemap
    try:
        sitemap_root = ET.fromstring((ROOT / "sitemap.xml").read_text(encoding="utf-8"))
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {node.text for node in sitemap_root.findall("sm:url/sm:loc", ns)}
        expected_locs = set()
        for page in build.PAGES:
            if not page.get("sitemap", True):
                continue
            slug = page["slug"]
            expected_locs.add(f"{SITE}/" if slug == "index.html" else f"{SITE}/{slug}")
        for slug in post_slugs:
            expected_locs.add(f"{SITE}/{slug}")
        if locs != expected_locs:
            error(f"sitemap mismatch: missing {sorted(expected_locs - locs)[:3]}, extra {sorted(locs - expected_locs)[:3]}")
    except ET.ParseError as exc:
        error(f"sitemap.xml: invalid XML ({exc})")

    # Feed
    try:
        feed_root = ET.fromstring((ROOT / "feed.xml").read_text(encoding="utf-8"))
        items = feed_root.findall("./channel/item")
        if len(items) != len(posts):
            error(f"feed.xml: {len(items)} items for {len(posts)} posts")
        for item in items:
            link = (item.findtext("link") or "").strip()
            if not link.startswith(SITE):
                error(f"feed.xml: bad item link {link}")
    except ET.ParseError as exc:
        error(f"feed.xml: invalid XML ({exc})")

    # llms.txt
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for slug in post_slugs:
        if f"{SITE}/{slug}" not in llms:
            error(f"llms.txt: missing {slug}")
            break
    for required_slug in ("solar-glossary.html", "calculators.html", "design-guides.html", "blog.html"):
        if f"{SITE}/{required_slug}" not in llms:
            error(f"llms.txt: missing core page {required_slug}")

    # Robots
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://pvdesk.website/sitemap.xml" not in robots:
        error("robots.txt: missing Sitemap reference")
    if "Disallow: /" in robots:
        error("robots.txt: contains Disallow: /")

    # CSS local font URLs
    css = (ROOT / "css" / "style.css").read_text(encoding="utf-8")
    for font_url in re.findall(r'url\("([^"]+)"\)', css):
        if font_url.startswith(("http", "data:")):
            continue
        if not (ROOT / "css" / font_url).resolve().exists():
            error(f"css: missing referenced asset {font_url}")

    if css.count("{") != css.count("}"):
        error("css/style.css: unbalanced braces")
    if "border-left" in css:
        error("css/style.css: coloured left-border pattern found")
    if "radial-gradient" in css:
        error("css/style.css: radial-gradient glow pattern found")
    if "section-eyebrow" in css:
        error("css/style.css: obsolete eyebrow-label pattern found")
    home_text = files_data.get("index.html", "")
    if "\u2014" in home_text or "&mdash;" in home_text:
        error("index.html: em dash found in homepage markup")
    if "section-eyebrow" in home_text:
        error("index.html: eyebrow label found on homepage")

    # Output
    print(f"Audited {len(expected_html)} pages, {len(posts)} blog posts")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in errors[:60]:
        print("  ERROR:", item)
    for item in warnings[:60]:
        print("  WARN:", item)
    if errors:
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    audit()
