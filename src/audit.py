#!/usr/bin/env python3
"""Pre-deploy audit for the generated PVDesk static site.

Checks metadata, structured data, internal links, anchors, accessibility
basics, generated SEO/AEO files, legacy redirect stubs and design-system
hygiene. Standard library only; run after ``python3 src/build.py``.

Usage:
    python3 src/audit.py
"""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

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


def resolve_local(url_path: str) -> str | None:
    """Resolve a site-local URL path to a repo-relative POSIX path."""
    clean = url_path.split("?")[0].split("#")[0]
    if clean.startswith("/"):
        relative = clean.lstrip("/")
    elif clean:
        relative = clean
    else:
        return None
    if relative == "" or url_path.endswith("/"):
        relative = (relative.rstrip("/") + "/index.html").lstrip("/")
    candidate = (ROOT / relative)
    try:
        candidate.relative_to(ROOT)
    except ValueError:
        return None
    if not candidate.exists() and candidate.is_dir():
        candidate = candidate / "index.html"
    return candidate.relative_to(ROOT).as_posix() if candidate.exists() else None


def audit() -> None:
    posts = blog_lib.load_posts()
    post_outs = {f"blogs/{post['slug']}.html": post for post in posts}
    page_outs = {build.page_out(page): page for page in build.PAGES}
    redirects = build.build_redirects(posts)

    expected_content = set(page_outs) | set(post_outs)
    expected_all = expected_content | set(redirects)

    # 1. Inventory: every generated HTML file must be expected.
    source_dirs = {".git", "src", "content", "assets"}
    actual_html = {
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*.html")
        if not (source_dirs & set(p.relative_to(ROOT).parts))
    }
    missing = sorted(expected_all - actual_html)
    extras = sorted(actual_html - expected_all)
    if missing:
        error(f"missing generated files: {missing[:6]}")
    if extras:
        error(f"unexpected HTML files: {extras[:6]}")

    # 2. Redirect stubs
    for old, target in redirects.items():
        path = ROOT / old
        if not path.exists():
            error(f"redirect stub missing: {old}")
            continue
        doc = path.read_text(encoding="utf-8")
        canonical = SITE + target
        if 'content="noindex, follow"' not in doc:
            error(f"{old}: redirect missing noindex")
        if f'<link rel="canonical" href="{canonical}">' not in doc:
            error(f"{old}: redirect canonical mismatch (expected {canonical})")
        if f'content="0; url={target}"' not in doc:
            error(f"{old}: redirect meta refresh mismatch (expected {target})")
        if f'window.location.replace({json.dumps(target)}' not in doc:
            error(f"{old}: redirect script mismatch")
        if f'href="{target}"' not in doc:
            error(f"{old}: redirect fallback link missing")

    # 3. Content pages
    titles: dict[str, str] = {}
    descriptions: dict[str, str] = {}
    ids_by_file: dict[str, set[str]] = {}
    anchors_to_check: list[tuple[str, str, str]] = []  # page, resolved target, fragment
    content_data: dict[str, str] = {}

    for out in sorted(expected_content):
        path = ROOT / out
        if not path.exists():
            continue
        html = path.read_text(encoding="utf-8")
        content_data[out] = html
        is_post = out in post_outs
        if out in page_outs:
            expected_canonical = build.page_canonical(page_outs[out])
        else:
            expected_canonical = build.post_canonical(post_outs[out])

        title_match = re.search(r"<title>(.*?)</title>", html, re.S)
        desc_match = re.search(r'<meta name="description" content="([^"]*)"', html)
        title = title_match.group(1).strip() if title_match else ""
        desc = desc_match.group(1) if desc_match else ""
        if not title:
            error(f"{out}: missing title")
        if not desc:
            error(f"{out}: missing meta description")
        if title in titles:
            error(f"{out}: duplicate title with {titles[title]}")
        titles[title] = out
        if desc in descriptions:
            error(f"{out}: duplicate description with {descriptions[desc]}")
        descriptions[desc] = out

        if len(title) > 72:
            warn(f"{out}: title is {len(title)} chars")
        if len(desc) > 160:
            warn(f"{out}: description is {len(desc)} chars")
        if len(desc) < 60:
            warn(f"{out}: description is short ({len(desc)} chars)")

        if '<html lang="en">' not in html:
            error(f"{out}: missing lang attribute")
        if 'name="viewport"' not in html:
            error(f"{out}: missing viewport meta")
        if 'id="main-content"' not in html:
            error(f"{out}: missing main landmark")
        if 'class="skip-link"' not in html:
            error(f"{out}: missing skip link")
        if f'<link rel="canonical" href="{expected_canonical}">' not in html:
            error(f"{out}: canonical mismatch (expected {expected_canonical})")
        if f'<meta property="og:url" content="{expected_canonical}">' not in html:
            error(f"{out}: og:url mismatch (expected {expected_canonical})")
        if 'name="robots"' not in html:
            error(f"{out}: missing robots meta")

        h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", html, re.S)
        if len(h1s) != 1:
            error(f"{out}: expected 1 <h1>, found {len(h1s)}")

        ids = re.findall(r'\sid="([^"]+)"', html)
        counts = Counter(ids)
        dups = [key for key, value in counts.items() if value > 1]
        if dups:
            error(f"{out}: duplicate ids {dups[:5]}")
        ids_by_file[out] = set(ids)

        for tag in re.findall(r"<img\b[^>]*>", html):
            if "alt=" not in tag:
                error(f"{out}: img without alt: {tag[:90]}")
            if "width=" not in tag or "height=" not in tag:
                warn(f"{out}: img without width/height: {tag[:90]}")

        # Links, assets and fragment targets
        for match in re.finditer(r'(?:href|src)="([^"]+)"', html):
            url = match.group(1)
            if url.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "#", "//")):
                continue
            url_path, _, fragment = url.partition("#")
            clean_path = url_path.split("?")[0]
            if clean_path in redirects:
                error(f"{out}: link points to legacy redirect URL {url}")
                continue
            resolved = resolve_local(url_path)
            if resolved is None:
                error(f"{out}: missing local target {url}")
                continue
            if resolved in redirects:
                error(f"{out}: link points to legacy redirect target {url}")
            if fragment and url_path:
                anchors_to_check.append((out, resolved, fragment))
        for anchor in re.findall(r'href="#([^"]+)"', html):
            if anchor not in ids_by_file[out]:
                error(f"{out}: missing in-page anchor #{anchor}")

        # Absolute internal URLs (JSON-LD, canonical references, share links)
        for match in re.finditer(r'https://pvdesk\.website(/[^"\'\s<>)]*)', html):
            internal = match.group(1)
            clean_internal = internal.split("#")[0].split("?")[0]
            if not clean_internal:
                clean_internal = "/"
            resolved = resolve_local(clean_internal)
            if resolved is None:
                error(f"{out}: missing absolute internal target {internal}")
            elif resolved in redirects:
                error(f"{out}: absolute URL points to legacy redirect target {internal}")

        # Structured data
        blocks = re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, re.S)
        types: list[str] = []
        schema_text = ""
        for block in blocks:
            try:
                data = json.loads(block)
            except json.JSONDecodeError as exc:
                error(f"{out}: invalid JSON-LD ({exc})")
                continue
            schema_text += json.dumps(data)
            graph = data.get("@graph", [data] if isinstance(data, dict) else [])
            for node in graph:
                if isinstance(node, dict):
                    types.append(str(node.get("@type", "")))
        for required in ("Organization", "WebSite"):
            if required not in types:
                error(f"{out}: JSON-LD missing sitewide {required}")
        if out != "index.html" and "BreadcrumbList" not in types:
            error(f"{out}: JSON-LD missing BreadcrumbList")
        if out == "404.html":
            if 'content="noindex' not in html:
                error(f"{out}: 404 page should be noindex")
        elif is_post:
            if "BlogPosting" not in types:
                error(f"{out}: blog post missing BlogPosting schema")
            if "mainEntityOfPage" not in schema_text:
                error(f"{out}: blog post schema missing mainEntityOfPage")
        if out == "glossary/index.html":
            if "DefinedTermSet" not in types:
                error(f"{out}: glossary missing DefinedTermSet schema")
        if out in ("calculators/load-calculator.html", "calculators/pv-sizing-calculator.html", "calculators/battery-calculator.html"):
            if "WebApplication" not in types:
                error(f"{out}: calculator missing WebApplication schema")
        if out.startswith("services/") and out != "services/index.html":
            if "Service" not in types:
                error(f"{out}: service page missing Service schema")
            if out != "services/work-with-us.html" and "FAQPage" not in types:
                error(f"{out}: service page missing FAQPage schema")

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
                error(f"{out}: stale artifact {forbidden!r}")
        if "<!--HEAD-->" in html or "<!--HOME_BLOG" in html:
            error(f"{out}: unprocessed build marker")
        if 'rel="preload"' not in html or 'href="/assets/css/style.css"' not in html:
            error(f"{out}: missing design-system stylesheet/font preload")

    # 4. Cross-page fragment anchors
    for page, target, fragment in anchors_to_check:
        if target in ids_by_file and fragment not in ids_by_file[target]:
            error(f"{page}: link to missing anchor #{fragment} in {target}")

    # 5. Section indexes & redirect integrity
    for required_dir in ("blogs", "guides", "calculators", "services", "glossary", "about", "contact", "privacy-policy", "terms", "disclaimer"):
        if not (ROOT / required_dir / "index.html").exists():
            error(f"missing section index: {required_dir}/index.html")
    blog_index = content_data.get("blogs/index.html", "")
    cards = len(re.findall(r'class="col-lg-4 col-md-6 blog-item"', blog_index))
    if cards != len(posts):
        error(f"blogs/index.html: {cards} cards for {len(posts)} posts")
    home_html = content_data.get("index.html", "")
    if len(re.findall(r'class="home-note"', home_html)) != 3:
        error("index.html: expected 3 home-note blog teasers")
    if "<!--BLOG_COUNT-->" in home_html:
        error("index.html: unprocessed blog count")
    for old in ("blog.html", "design-guides.html", "calculators.html", "solar-design-basics.html", "work-with-us.html", "about.html", "contact.html"):
        if old not in redirects:
            error(f"missing expected legacy redirect for {old}")

    # 6. Root files and organized source layout
    for required_file in ("CNAME", ".nojekyll", "robots.txt", "sitemap.xml", "feed.xml", "llms.txt", "ads.txt", "index.html", "404.html"):
        if not (ROOT / required_file).exists():
            error(f"missing required root file: {required_file}")
    for required_path in ("src/build.py", "src/blog_lib.py", "src/audit.py", "content/pages", "content/blogs", "assets/css/style.css", "assets/js/main.js", "assets/img", "assets/fonts"):
        if not (ROOT / required_path).exists():
            error(f"missing organized source path: {required_path}")

    # 7. Robots, sitemap and feed
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://pvdesk.website/sitemap.xml" not in robots:
        error("robots.txt: missing Sitemap reference")
    if re.search(r"^Disallow:\s*/\s*$", robots, re.M):
        error("robots.txt: blocks the whole site")

    try:
        sm = ET.fromstring((ROOT / "sitemap.xml").read_text(encoding="utf-8"))
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {node.text for node in sm.findall("sm:url/sm:loc", ns)}
        expected_locs = {
            build.page_canonical(page) for page in build.PAGES if page.get("sitemap", True)
        } | {build.post_canonical(post) for post in posts}
        if locs != expected_locs:
            error(
                "sitemap mismatch: missing "
                f"{sorted(expected_locs - locs)[:3]}, extra {sorted(locs - expected_locs)[:3]}"
            )
        for loc in locs:
            if loc.endswith(".html") and not (ROOT / loc[len(SITE):].lstrip("/")).exists():
                error(f"sitemap URL has no generated file: {loc}")
    except ET.ParseError as exc:
        error(f"sitemap.xml: invalid XML ({exc})")

    try:
        feed = ET.fromstring((ROOT / "feed.xml").read_text(encoding="utf-8"))
        items = feed.findall("./channel/item")
        if len(items) != len(posts):
            error(f"feed.xml: {len(items)} items for {len(posts)} posts")
        for item in items:
            link = (item.findtext("link") or "").strip()
            if link not in {build.post_canonical(post) for post in posts}:
                error(f"feed.xml: unexpected item link {link}")
                break
    except ET.ParseError as exc:
        error(f"feed.xml: invalid XML ({exc})")

    # 8. llms.txt
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for post in posts:
        if build.post_canonical(post) not in llms:
            error(f"llms.txt: missing {build.post_url(post)}")
            break
    for required_path in ("https://pvdesk.website/services/", "https://pvdesk.website/calculators/", "https://pvdesk.website/guides/", "https://pvdesk.website/blogs/", "https://pvdesk.website/glossary/", "https://pvdesk.website/services/solar-panel-cleaning.html"):
        if required_path not in llms:
            error(f"llms.txt: missing {required_path}")

    # 9. CSS
    css_path = ROOT / "assets" / "css" / "style.css"
    css = css_path.read_text(encoding="utf-8")
    for font_url in re.findall(r'url\("([^"]+)"\)', css):
        if font_url.startswith(("http", "data:")):
            continue
        if not (css_path.parent / font_url).resolve().exists():
            error(f"assets/css/style.css: missing referenced asset {font_url}")
    if css.count("{") != css.count("}"):
        error("assets/css/style.css: unbalanced braces")
    if "border-left" in css:
        error("assets/css/style.css: coloured left-border pattern found")
    if "radial-gradient" in css:
        error("assets/css/style.css: radial-gradient glow pattern found")
    if "section-eyebrow" in css:
        error("assets/css/style.css: obsolete eyebrow-label pattern found")
    if "\u2014" in home_html or "&mdash;" in home_html:
        error("index.html: em dash found in homepage markup")
    if "section-eyebrow" in home_html:
        error("index.html: eyebrow label found on homepage")

    # 10. New content checks
    if len(posts) < 55:
        error(f"expected at least 55 blog posts, found {len(posts)}")
    for pdf_slug in ("how-a-solar-system-works", "solar-system-sizes-1kw-to-10mw", "solar-mounting-structures-types-installation", "solar-panel-ratings-explained", "what-does-a-solar-inverter-do"):
        if f"blogs/{pdf_slug}.html" not in post_outs:
            error(f"missing PDF-derived article: {pdf_slug}")
    figure_pages = {
        "how-a-solar-system-works": 2,
        "solar-system-sizes-1kw-to-10mw": 1,
        "solar-mounting-structures-types-installation": 3,
    }
    for slug, min_figures in figure_pages.items():
        doc = content_data.get(f"blogs/{slug}.html", "")
        count = len(re.findall(r'class="article-figure"', doc))
        if count < min_figures:
            error(f"blogs/{slug}.html: expected {min_figures} article figures, found {count}")

    print(f"Audited {len(expected_content)} content pages, {len(posts)} blog posts, {len(redirects)} legacy redirects")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in errors[:80]:
        print("  ERROR:", item)
    for item in warnings[:80]:
        print("  WARN:", item)
    if errors or warnings:
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    audit()
