#!/usr/bin/env python3
"""PVDesk static site builder.

Wraps HTML body fragments in content/pages/*.html with the shared head, topbar,
navigation, footer, floating contact controls and scripts, then writes final
pages into their section folders (blogs/, guides/, calculators/, services/,
glossary/, about/, contact/, legal folders), root index/404, and noindex
legacy root URL redirects via a small router in 404.html. Static assets live
under assets/ and are emitted as root-absolute /assets/... URLs.

Usage:
    python3 src/build.py
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path

import blog_lib

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "content" / "pages"

SITE = "https://pvdesk.website"
BRAND = "PVDesk"
AUTHOR = "Owais Khawaja"
LINKEDIN = "https://www.linkedin.com/in/the-mohammad-owais/"
TAGLINE = "Solar design, structures and calculators"
PHONE_DISPLAY = "0317 1084016"
PHONE_TEL = "+923171084016"
WHATSAPP = "923171084016"
WHATSAPP_DISPLAY = "+92 317 1084016"
DEVELOPER_WHATSAPP = "923485768439"
DEVELOPER_WHATSAPP_DISPLAY = "+92 348 5768439"
EMAIL = "hello@pvdesk.website"
LASTMOD = "2026-12-18"
DEFAULT_OG = "assets/img/og/default.png"
CATEGORY_OG = {
    "design": "assets/img/og/design.png",
    "structures": "assets/img/og/structures.png",
    "batteries": "assets/img/og/batteries.png",
    "cables": "assets/img/og/cables.png",
    "planning": "assets/img/og/planning.png",
    "basics": "assets/img/og/basics.png",
    "maintenance": "assets/img/og/maintenance.png",
}
CATEGORY_HEADER = {
    "design": "assets/img/header-array.svg",
    "structures": "assets/img/header-structures.svg",
    "batteries": "assets/img/header-electrical.svg",
    "cables": "assets/img/header-electrical.svg",
    "planning": "assets/img/header-calculator.svg",
    "basics": "assets/img/header-array.svg",
    "maintenance": "assets/img/header-electrical.svg",
}

GUIDE_SLUGS = {
    "solar-design-basics.html",
    "solar-tilt-angle-guide.html",
    "solar-string-sizing-guide.html",
    "solar-cable-sizing-guide.html",
    "solar-mounting-structures-guide.html",
    "wind-load-solar-mounting.html",
    "battery-bank-sizing-guide.html",
    "solar-site-survey-checklist.html",
}
CALC_SLUGS = {
    "load-calculator.html",
    "pv-sizing-calculator.html",
    "battery-calculator.html",
}
DIRECTORY_INDEX_SLUGS = {
    "blog.html": "blogs",
    "design-guides.html": "guides",
    "calculators.html": "calculators",
    "services.html": "services",
    "solar-glossary.html": "glossary",
}
FOLDER_PAGES = {
    "about.html": "about",
    "contact.html": "contact",
    "privacy-policy.html": "privacy-policy",
    "terms.html": "terms",
    "disclaimer.html": "disclaimer",
}
SERVICE_SLUGS = {
    "services.html",
    "solar-design-review.html",
    "solar-panel-cleaning.html",
    "inverter-cleaning.html",
    "mc4-connector-replacement.html",
    "solar-fault-diagnosis.html",
    "solar-maintenance-plan.html",
    "work-with-us.html",
}


def page_out(page: dict) -> str:
    """Output file path relative to the repository root."""
    if page.get("out"):
        return page["out"]
    slug = page["slug"]
    if slug == "index.html":
        return "index.html"
    if slug == "404.html":
        return "404.html"
    if slug in DIRECTORY_INDEX_SLUGS:
        return f"{DIRECTORY_INDEX_SLUGS[slug]}/index.html"
    if slug in GUIDE_SLUGS:
        return f"guides/{slug}"
    if slug in CALC_SLUGS:
        return f"calculators/{slug}"
    if slug in SERVICE_SLUGS:
        return f"services/{slug}"
    if slug in FOLDER_PAGES:
        return f"{FOLDER_PAGES[slug]}/index.html"
    raise KeyError(f"no output path for {slug}")


def page_url(page: dict) -> str:
    """Canonical site-relative URL (directory URLs end with a slash)."""
    if page.get("url"):
        return page["url"]
    out = page_out(page)
    if out == "index.html":
        return "/"
    if out.endswith("/index.html"):
        return "/" + out[: -len("index.html")]
    return "/" + out


def page_canonical(page: dict) -> str:
    return SITE + page_url(page)


def post_url(post: dict) -> str:
    return f"/blogs/{post['slug']}.html"


def post_canonical(post: dict) -> str:
    return SITE + post_url(post)

# slug (file name), title, description, keywords, priority, changefreq, active nav id
PAGES = [
    dict(
        slug="index.html",
        title="PVDesk – Solar Design, Structure & Calculators",
        description="PVDesk is a free solar engineering desk: practical PV design guides, mounting structure explainers and browser-based calculators for solar projects worldwide.",
        keywords="solar design, solar calculators, pv sizing calculator, solar mounting structures, solar engineering, solar load calculator, battery sizing, solar tilt angle, string sizing",
        priority="1.0",
        changefreq="weekly",
        active="home",
    ),
    dict(
        slug="calculators.html",
        title="Solar Calculators – Load, PV Array & Battery Sizing | PVDesk",
        description="Free solar calculators for appliance load, PV array sizing with peak sun hours, and battery bank sizing with depth of discharge, autonomy and efficiency.",
        keywords="solar calculator, solar load calculator, pv array sizing calculator, battery bank calculator, solar system sizing",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
        crumb="Calculators",
        og_image="assets/img/og/calculators.png",
    ),
    dict(
        slug="load-calculator.html",
        title="Solar Load Calculator – Appliance Load & System Size | PVDesk",
        description="Add appliances to estimate connected load, daily and monthly kWh, solar system size, panel count and optional battery storage. Free, instant, no sign-up.",
        keywords="solar load calculator, appliance load calculator, solar system size calculator, kwh calculator, solar panel calculator",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
    ),
    dict(
        slug="pv-sizing-calculator.html",
        title="PV Array Sizing Calculator – Panel Count & Output | PVDesk",
        description="Calculate solar array capacity, panel count, module area and expected daily, monthly and annual generation from your energy use and peak sun hours.",
        keywords="pv sizing calculator, solar array sizing, solar panel calculator, kwp calculator, solar generation calculator",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
    ),
    dict(
        slug="battery-calculator.html",
        title="Solar Battery Bank Sizing Calculator (kWh & Ah) | PVDesk",
        description="Size a solar battery bank from daily energy use, autonomy days, depth of discharge and round-trip efficiency. Get nominal kWh, Ah capacity and battery count.",
        keywords="battery bank calculator, solar battery sizing, battery kwh calculator, battery ah calculator, off grid battery sizing",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
    ),
    dict(
        slug="design-guides.html",
        title="Solar Design Guides – Engineering Articles | PVDesk",
        description="Practical solar design guides on system sizing, string and cable selection, tilt angles, mounting structures, wind loading and site surveys.",
        keywords="solar design guide, solar pv design, solar engineering articles, solar installation guide, pv system design",
        priority="0.8",
        changefreq="weekly",
        active="guides",
    ),
    dict(
        slug="solar-design-basics.html",
        title="How to Design a Grid-Tied Solar PV System: Step by Step | PVDesk",
        description="Design a grid-tied solar PV system step by step: load assessment, array sizing, inverter and string selection, DC/AC ratio and yield, with a worked example.",
        keywords="how to design solar pv system, grid tied solar design, solar system design steps, pv system sizing, dc ac ratio",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-tilt-angle-guide.html",
        title="Optimum Solar Panel Tilt Angle and Azimuth Guide | PVDesk",
        description="How to choose solar panel tilt angle and azimuth: latitude rules, seasonal trade-offs, roof pitch, inter-row shading spacing and practical adjustment tips.",
        keywords="solar panel tilt angle, optimum tilt angle, solar azimuth, inter row spacing, solar panel angle calculator",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-string-sizing-guide.html",
        title="Solar String Sizing: Voltage Window, Temperature & MPPT | PVDesk",
        description="Learn how to size solar strings: module Voc and temperature coefficients, cold-weather voltage checks, MPPT window, parallel strings and worked examples.",
        keywords="solar string sizing, string voltage calculator, voc temperature coefficient, mppt voltage window, solar panel string design",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-cable-sizing-guide.html",
        title="Solar Cable Sizing: Current, Voltage Drop & Protection | PVDesk",
        description="How to size DC and AC solar cables: current capacity, 1.25 safety factor, voltage drop calculations, connectors and protection, with worked examples.",
        keywords="solar cable sizing, dc cable size solar, voltage drop calculator solar, solar cable current capacity, pv wire sizing",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-mounting-structures-guide.html",
        title="Solar Mounting Structures: Types, Materials & Design | PVDesk",
        description="A practical guide to solar mounting structures: roof rails, ballasted flat roofs, ground mounts, materials, corrosion, waterproofing and structural checks.",
        keywords="solar mounting structures, solar mounting system types, ground mount solar structure, rooftop solar structure design, solar racking",
        priority="0.8",
        changefreq="monthly",
        active="structures",
    ),
    dict(
        slug="wind-load-solar-mounting.html",
        title="Wind Load on Solar Mounting: Uplift & Design Checks | PVDesk",
        description="Understand wind load on solar mounting structures: basic wind pressure, roof zones, uplift and ballast checks, worked example and common design mistakes.",
        keywords="wind load solar mounting, solar panel wind uplift, ballast calculation solar, roof wind zones solar, solar structure design",
        priority="0.8",
        changefreq="monthly",
        active="structures",
    ),
    dict(
        slug="battery-bank-sizing-guide.html",
        title="How to Size a Solar Battery Bank: kWh, DoD & Autonomy | PVDesk",
        description="Size a solar battery bank step by step: daily energy, autonomy, depth of discharge, efficiency, C-rate and a worked example comparing lithium and lead-acid.",
        keywords="how to size battery bank, solar battery sizing, depth of discharge, battery autonomy, battery c rate solar",
        priority="0.8",
        changefreq="monthly",
        active="guides",
    ),
    dict(
        slug="solar-site-survey-checklist.html",
        title="Solar Site Survey Checklist for Installers & Engineers | PVDesk",
        description="A practical solar site survey checklist: roof condition, orientation, shading, structural and electrical checks, metering and documentation before you design.",
        keywords="solar site survey checklist, rooftop solar survey, solar site assessment, shading survey, solar installation checklist",
        priority="0.8",
        changefreq="monthly",
        active="guides",
    ),
    dict(
        slug="blog.html",
        title="PVDesk Blog – Practical Solar Engineering Articles & Explainers",
        description="Practical solar engineering articles on PV design, mounting structures, batteries, protection, planning and troubleshooting, with formulas and worked examples.",
        keywords="solar blog, solar engineering articles, pv design blog, solar mounting structures, solar battery guide, solar troubleshooting",
        priority="0.9",
        changefreq="weekly",
        active="blog",
    ),
    dict(
        slug="solar-glossary.html",
        title="Solar Glossary: 50 PV Design Terms Explained | PVDesk",
        description="Plain-English definitions of solar PV terms: kWp, peak sun hours, MPPT, performance ratio, DoD, C-rate, albedo, PID and more, with links to the guides.",
        keywords="solar glossary, solar pv terms, solar terminology, kwp meaning, peak sun hours, mppt meaning, solar battery terms",
        priority="0.8",
        changefreq="monthly",
        active="guides",
        crumb="Solar Glossary",
    ),
    dict(
        slug="services.html",
        title="Solar Design, Maintenance & Repair Services | PVDesk",
        description="Independent solar design reviews plus panel washing, inverter cleaning, MC4 replacement, fault diagnosis and annual maintenance via local technicians.",
        keywords="solar services, solar panel cleaning service, inverter cleaning, mc4 connector replacement, solar fault diagnosis, annual solar maintenance, solar design review",
        priority="0.9",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="solar-design-review.html",
        title="Independent Solar Design Review & Sizing Check | PVDesk",
        description="Get an independent check of a solar quote or design: load estimate, array and inverter sizing, string voltage, cables, protection, structure and yield claims.",
        keywords="solar design review, solar quote check, pv sizing check, independent solar review, solar second opinion",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="solar-panel-cleaning.html",
        title="Solar Panel Cleaning & Washing Service | PVDesk",
        description="Professional solar panel washing removes dust, droppings and salt to recover lost output. See what is included, when to schedule and how to request a visit.",
        keywords="solar panel cleaning, solar panel washing service, clean solar panels, solar panel maintenance, rooftop solar cleaning",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="inverter-cleaning.html",
        title="Solar Inverter Cleaning & Cooling Maintenance | PVDesk",
        description="Dust and blocked airflow make solar inverters run hot and derate. See what inverter cleaning covers, what is left to a qualified technician and when to book.",
        keywords="solar inverter cleaning, inverter cooling maintenance, inverter overheating, clean inverter heatsink, inverter derating",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="mc4-connector-replacement.html",
        title="MC4 Connector Replacement & DC Wiring Repair | PVDesk",
        description="Damaged, mismatched or poorly crimped MC4 connectors cause heat, arcing and insulation faults. See what replacement covers and how to request it safely.",
        keywords="mc4 connector replacement, solar connector repair, pv dc wiring repair, burnt mc4 connector, solar connector crimping",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="solar-fault-diagnosis.html",
        title="Solar Fault Diagnosis & Clearing Service | PVDesk",
        description="Inverter alarms, low output, tripped breakers, wet-weather trips and string faults diagnosed systematically. See the checks, process and how to request a visit.",
        keywords="solar fault diagnosis, solar inverter fault, solar system troubleshooting, solar ground fault repair, solar string fault",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="solar-maintenance-plan.html",
        title="Annual Solar Maintenance Plan & Inspection | PVDesk",
        description="Yearly solar maintenance covering visual, thermal, electrical, structure, earthing and inverter checks, with an action list before faults become failures.",
        keywords="annual solar maintenance, solar inspection service, solar preventive maintenance, solar health check, solar system maintenance plan",
        priority="0.8",
        changefreq="monthly",
        active="services",
        legacy=False,
    ),
    dict(
        slug="about.html",
        title="About PVDesk – Solar Design, Structure & Calculators",
        description="PVDesk is an independent solar engineering resource: original design guides, mounting structure explainers and free calculators for a worldwide audience.",
        keywords="about pvdesk, solar engineering website, solar design resources",
        priority="0.6",
        changefreq="yearly",
        active="about",
    ),
    dict(
        slug="contact.html",
        title="Contact PVDesk – Questions, Feedback & Design Enquiries",
        description="Contact PVDesk with questions, feedback, corrections or solar design and engineering enquiries. Reach us on WhatsApp, phone or email.",
        keywords="contact pvdesk, solar design enquiry, solar engineering consultation",
        priority="0.7",
        changefreq="yearly",
        active="contact",
    ),
    dict(
        slug="work-with-us.html",
        title="Work With Us – Solar Design & Engineering Support | PVDesk",
        description="Need a solar design review, system sizing or installation support? PVDesk connects homeowners, installers and EPC teams with practical solar engineering help.",
        keywords="solar design services, solar engineering consultation, pv design review, solar installation support",
        priority="0.7",
        changefreq="monthly",
        active="services",
    ),
    dict(
        slug="privacy-policy.html",
        title="Privacy Policy | PVDesk",
        description="How PVDesk handles personal data, cookies, analytics, advertising (including Google AdSense), local storage and your privacy rights.",
        keywords="pvdesk privacy policy",
        priority="0.3",
        changefreq="yearly",
        active="none",
    ),
    dict(
        slug="terms.html",
        title="Terms of Use | PVDesk",
        description="The terms that apply when you use PVDesk's calculators, guides and website content.",
        keywords="pvdesk terms of use",
        priority="0.3",
        changefreq="yearly",
        active="none",
    ),
    dict(
        slug="disclaimer.html",
        title="Engineering Disclaimer | PVDesk",
        description="PVDesk's calculators and guides provide general educational estimates only, not professional engineering design or local code compliance.",
        keywords="pvdesk disclaimer, solar calculator disclaimer, engineering disclaimer",
        priority="0.3",
        changefreq="yearly",
        active="none",
    ),
    dict(
        slug="404.html",
        title="Page Not Found | PVDesk",
        description="The page you were looking for could not be found on PVDesk. Browse the calculators, design guides and blog to find what you need.",
        keywords="",
        priority="0.1",
        changefreq="yearly",
        active="none",
        robots="noindex, follow",
        sitemap=False,
        base=True,
    ),
]


def esc(value: str) -> str:
    return html.escape(value, quote=True)


def _page_link_map(posts: list[dict]) -> dict[str, str]:
    """Map legacy root filenames to their new canonical URLs."""
    links = {page["slug"]: page_url(page) for page in PAGES}
    for post in posts:
        links[f"{post['slug']}.html"] = post_url(post)
    return links


_ASSET_PREFIX_REWRITES = {
    "assets/": "/assets/",
    "css/": "/assets/css/",
    "js/": "/assets/js/",
    "img/": "/assets/img/",
    "fonts/": "/assets/fonts/",
}
_ASSET_ABSOLUTE_REWRITES = (
    ("img/", "assets/img/"),
    ("css/", "assets/css/"),
    ("js/", "assets/js/"),
    ("fonts/", "assets/fonts/"),
)
_ROOT_FILES = {"feed.xml", "llms.txt", "robots.txt", "sitemap.xml"}


def finalize_html(doc: str, posts: list[dict]) -> str:
    """Rewrite links and assets to root-absolute, section-aware PVDesk URLs."""
    link_map = _page_link_map(posts)
    # Update absolute internal page URLs first (JSON-LD, hard-coded links, breadcrumbs)
    for old, new in sorted(link_map.items(), key=lambda item: -len(item[0])):
        doc = doc.replace(f"{SITE}/{old}", f"{SITE}{new}")
    # Safety net for any absolute asset URLs in structured data
    for old_prefix, new_prefix in _ASSET_ABSOLUTE_REWRITES:
        doc = doc.replace(f"{SITE}/{old_prefix}", f"{SITE}/{new_prefix}")

    def rewrite_attr(match: re.Match) -> str:
        attr, url = match.group(1), match.group(2)
        if url.startswith(("http://", "https://", "mailto:", "tel:", "data:", "javascript:", "#", "//")):
            return match.group(0)
        path, hash_sep, fragment = url.partition("#")
        path_only, query_sep, query = path.partition("?")
        suffix = (("?" + query) if query_sep else "") + (("#" + fragment) if hash_sep else "")
        if path_only in link_map:
            return f'{attr}="{link_map[path_only]}{suffix}"'
        for prefix, target in _ASSET_PREFIX_REWRITES.items():
            if path_only.startswith(prefix):
                return f'{attr}="{target}{path_only[len(prefix):]}{suffix}"'
        if path_only in _ROOT_FILES:
            return f'{attr}="/{path_only}{suffix}"'
        if path_only.startswith("/") or path_only == "":
            return match.group(0)
        return match.group(0)

    return re.sub(r'\b(href|src)="([^"]*)"', rewrite_attr, doc)


def build_redirects(posts: list[dict]) -> dict[str, str]:
    """Legacy root URL -> canonical new URL redirect map."""
    redirects: dict[str, str] = {}
    for page in PAGES:
        if page["slug"] in ("index.html", "404.html"):
            continue
        if page.get("legacy", True) and page_url(page) != "/" + page["slug"]:
            redirects[page["slug"]] = page_url(page)
    for post in posts:
        legacy = str(post.get("legacy", "true")).strip().lower() != "false"
        if legacy:
            redirects[f"{post['slug']}.html"] = post_url(post)
    return redirects


def legacy_redirect_head(redirects: dict[str, str]) -> str:
    """Inline router injected into 404.html to redirect old flat URLs."""
    mapping = json.dumps(redirects, ensure_ascii=False, separators=(",", ":"))
    return f"""    <script>
        (function () {{
            var legacy = {mapping};
            var path = location.pathname.replace(/^\\/+|\\/+$/g, "");
            if (Object.prototype.hasOwnProperty.call(legacy, path)) {{
                location.replace(legacy[path] + location.search + location.hash);
            }}
        }})();
    </script>
"""


def add_legacy_redirects(doc: str, redirects: dict[str, str]) -> str:
    """Insert the legacy redirect router early in the 404 document head."""
    marker = '    <meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
    if marker not in doc:
        raise ValueError("404 page is missing the viewport meta tag")
    return doc.replace(marker, marker + legacy_redirect_head(redirects), 1)


def head(page: dict, extra_head: str = "") -> str:
    canonical = page_canonical(page)
    og_image_path = page.get("og_image", DEFAULT_OG).lstrip("/")
    og_image = f"{SITE}/{og_image_path}"
    og_image_alt = esc(
        page.get(
            "og_image_alt",
            "PVDesk: solar design, structures and calculators",
        )
    )
    og_type = esc(page.get("og_type", "website"))
    title = esc(page["title"])
    description = esc(page["description"])
    keywords = esc(page.get("keywords", ""))
    robots = esc(
        page.get(
            "robots",
            "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1",
        )
    )
    base_tag = '\n    <base href="/">' if page.get("base") else ""
    article_meta = ""
    if page.get("published"):
        article_meta = f"""
    <meta property="article:published_time" content="{esc(page['published'])}">
    <meta property="article:modified_time" content="{esc(page.get('modified', page['published']))}">
    <meta property="article:section" content="{esc(page.get('section', ''))}">"""

    site_schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{SITE}/#organization",
                "name": "PVDesk",
                "alternateName": "PVDesk Solar Engineering",
                "url": f"{SITE}/",
                "logo": {
                    "@type": "ImageObject",
                    "url": f"{SITE}/assets/img/logo-512.png",
                    "width": 512,
                    "height": 512,
                },
                "description": "Independent solar engineering desk publishing practical PV design guides, mounting structure explainers and free browser-based calculators.",
                "slogan": TAGLINE,
                "email": EMAIL,
                "telephone": PHONE_TEL,
                "sameAs": [LINKEDIN],
                "contactPoint": {
                    "@type": "ContactPoint",
                    "telephone": PHONE_TEL,
                    "email": EMAIL,
                    "contactType": "customer support",
                    "availableLanguage": "English",
                },
                "areaServed": "Worldwide",
                "knowsAbout": [
                    "Solar photovoltaic system design",
                    "PV array sizing",
                    "Solar mounting structures",
                    "Wind loading on solar arrays",
                    "Solar battery bank sizing",
                    "Solar cable sizing and protection",
                    "Solar panel cleaning and maintenance",
                    "Solar inverter cooling maintenance",
                    "MC4 connector replacement and DC fault diagnosis",
                ],
            },
            {
                "@type": "WebSite",
                "@id": f"{SITE}/#website",
                "url": f"{SITE}/",
                "name": "PVDesk",
                "description": TAGLINE,
                "publisher": {"@id": f"{SITE}/#organization"},
                "inLanguage": "en",
            },
        ],
    }

    return f"""<!DOCTYPE html>
<html lang="en">

<head>{base_tag}
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="{keywords}">
    <meta name="author" content="{esc(page.get('author', AUTHOR))}">
    <meta name="robots" content="{robots}">
    <meta name="theme-color" content="#10251D">
    <meta name="color-scheme" content="light">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph / social -->
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="PVDesk">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{og_image_alt}">
    <meta property="og:locale" content="en_US">{article_meta}
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{og_image}">
    <meta name="twitter:image:alt" content="{og_image_alt}">

    <!-- Favicon -->
    <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
    <link rel="icon" href="assets/img/favicon.ico" sizes="any">
    <link rel="apple-touch-icon" href="assets/img/logo-192.png">

    <!-- Self-hosted typefaces: Bricolage Grotesque (display), IBM Plex Sans (body), IBM Plex Mono (data) -->
    <link rel="preload" href="assets/fonts/bricolage-grotesque-latin.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="preload" href="assets/fonts/ibm-plex-sans-latin.woff2" as="font" type="font/woff2" crossorigin>

    <!-- Icons -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.10.0/css/all.min.css" rel="stylesheet">

    <!-- Bootstrap + PVDesk stylesheet -->
    <link href="assets/css/bootstrap.min.css" rel="stylesheet">
    <link href="assets/css/style.css" rel="stylesheet">
    <link rel="alternate" type="application/rss+xml" title="PVDesk Blog" href="{SITE}/feed.xml">

    <!-- Google AdSense: after approval, paste your AdSense verification / ad code here -->

    <script type="application/ld+json">
    {json.dumps(site_schema, ensure_ascii=False, indent=2).replace(chr(10), chr(10) + '    ')}
    </script>
{extra_head}
</head>
"""


def topbar() -> str:
    return f"""    <!-- Topbar Start -->
    <div class="topbar d-none d-xl-block">
        <div class="container">
            <div class="d-flex align-items-center justify-content-between py-2">
                <div class="d-flex align-items-center">
                    <span class="me-4"><i class="fas fa-phone-alt text-accent me-2"></i><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
                    <span class="me-4"><i class="fab fa-whatsapp text-accent me-2"></i><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{WHATSAPP_DISPLAY}</a></span>
                    <span class="me-4"><i class="fas fa-envelope text-accent me-2"></i><a href="mailto:{EMAIL}">{EMAIL}</a></span>
                </div>
                <div class="d-flex align-items-center">
                    <span class="topbar-tagline"><i class="fas fa-solar-panel text-accent me-2"></i>Solar design, structures and calculators</span>
                </div>
            </div>
        </div>
    </div>
    <!-- Topbar End -->
"""


def nav_link(href: str, label: str, active: bool = False) -> str:
    cls = "nav-link active" if active else "nav-link"
    aria = ' aria-current="page"' if active else ""
    return f'                    <li class="nav-item"><a href="{href}" class="{cls}"{aria}>{label}</a></li>'


def navbar(active: str) -> str:
    def act(keys):
        return " active" if active in keys else ""

    return f"""    <!-- Navbar Start -->
    <nav class="navbar navbar-expand-xl navbar-pro sticky-top p-0">
        <div class="container">
            <a href="index.html" class="navbar-brand d-flex align-items-center" aria-label="PVDesk home">
                <img src="assets/img/logo-mark.svg" alt="" width="40" height="40">
                <span class="brand-word">PV<span>Desk</span></span>
            </a>
            <button type="button" class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#navbarCollapse" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarCollapse">
                <ul class="navbar-nav ms-auto p-4 p-lg-0 align-items-lg-center">
                    {nav_link("index.html", "Home", active == "home").strip()}
                    <li class="nav-item dropdown">
                        <a href="calculators.html" class="nav-link dropdown-toggle{act({'calculators'})}" role="button" data-bs-toggle="dropdown" aria-expanded="false">Calculators</a>
                        <div class="dropdown-menu bg-light m-0">
                            <a class="dropdown-item" href="load-calculator.html">Solar Load Calculator</a>
                            <a class="dropdown-item" href="pv-sizing-calculator.html">PV Array Sizing</a>
                            <a class="dropdown-item" href="battery-calculator.html">Battery Bank Sizing</a>
                            <div class="dropdown-divider"></div>
                            <a class="dropdown-item" href="calculators.html">All Calculators</a>
                        </div>
                    </li>
                    <li class="nav-item dropdown">
                        <a href="design-guides.html" class="nav-link dropdown-toggle{act({'guides', 'design', 'structures'})}" role="button" data-bs-toggle="dropdown" aria-expanded="false">Guides</a>
                        <div class="dropdown-menu bg-light m-0">
                            <a class="dropdown-item" href="design-guides.html">All design guides</a>
                            <a class="dropdown-item" href="solar-design-basics.html">How to Design a PV System</a>
                            <a class="dropdown-item" href="solar-tilt-angle-guide.html">Tilt Angle &amp; Azimuth</a>
                            <a class="dropdown-item" href="solar-string-sizing-guide.html">String Sizing</a>
                            <a class="dropdown-item" href="solar-cable-sizing-guide.html">Cable Sizing</a>
                            <a class="dropdown-item" href="solar-mounting-structures-guide.html">Mounting Structures</a>
                            <a class="dropdown-item" href="wind-load-solar-mounting.html">Wind Load &amp; Uplift</a>
                            <a class="dropdown-item" href="solar-glossary.html">Solar Glossary</a>
                        </div>
                    </li>
                    <li class="nav-item dropdown">
                        <a href="services.html" class="nav-link dropdown-toggle{act({'services', 'work'})}" role="button" data-bs-toggle="dropdown" aria-expanded="false">Services</a>
                        <div class="dropdown-menu bg-light m-0">
                            <a class="dropdown-item" href="services.html">All services</a>
                            <a class="dropdown-item" href="solar-design-review.html">Solar design review</a>
                            <a class="dropdown-item" href="solar-panel-cleaning.html">Panel cleaning &amp; washing</a>
                            <a class="dropdown-item" href="inverter-cleaning.html">Inverter cleaning</a>
                            <a class="dropdown-item" href="mc4-connector-replacement.html">MC4 connector replacement</a>
                            <a class="dropdown-item" href="solar-fault-diagnosis.html">Fault diagnosis &amp; clearing</a>
                            <a class="dropdown-item" href="solar-maintenance-plan.html">Annual maintenance plan</a>
                            <a class="dropdown-item" href="work-with-us.html">Design &amp; engineering support</a>
                        </div>
                    </li>
                    <li class="nav-item"><a href="blog.html" class="nav-link{act({'blog'})}">Blog</a></li>
                    <li class="nav-item"><a href="about.html" class="nav-link{act({'about'})}">About</a></li>
                    <li class="nav-item"><a href="contact.html" class="nav-link{act({'contact'})}">Contact</a></li>
                </ul>
                <a href="contact.html#get-quote" class="btn btn-accent px-4 navbar-cta">Get a Quote<i class="fas fa-arrow-right ms-2" aria-hidden="true"></i></a>
                <div class="navbar-extra">
                    <p class="navbar-extra-title">Talk to PVDesk</p>
                    <a class="navbar-mobile-contact" href="tel:{PHONE_TEL}">
                        <i class="fas fa-phone-alt"></i><span>{PHONE_DISPLAY}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="https://wa.me/{WHATSAPP}?text=Hello%20PVDesk%2C%20I%20need%20help%20with%20a%20solar%20service." target="_blank" rel="noopener">
                        <i class="fab fa-whatsapp"></i><span>WhatsApp {WHATSAPP_DISPLAY}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="mailto:{EMAIL}">
                        <i class="fas fa-envelope"></i><span>{EMAIL}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="services.html">
                        <i class="fas fa-tools"></i><span>Services &amp; maintenance</span>
                    </a>
                </div>
            </div>
        </div>
    </nav>
    <!-- Navbar End -->
"""


def footer() -> str:
    return f"""    <!-- Footer Start -->
    <footer class="footer">
        <div class="container footer-main">
            <div class="footer-top">
                <div class="footer-brand-block">
                    <a href="index.html" class="footer-brand" aria-label="PVDesk home">
                        <img src="assets/img/logo-mark.svg" alt="" width="44" height="44">
                        <span>PV<em>Desk</em></span>
                    </a>
                    <p class="footer-statement">Solar design, structures and calculators.</p>
                    <p class="footer-about">Practical engineering resources for homeowners, solar engineers,
                        installers, students and EPC teams, worldwide.</p>
                    <ul class="footer-contact">
                        <li><i class="fas fa-phone-alt" aria-hidden="true"></i><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
                        <li><i class="fab fa-whatsapp" aria-hidden="true"></i><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{WHATSAPP_DISPLAY}</a></li>
                        <li><i class="fas fa-envelope" aria-hidden="true"></i><a href="mailto:{EMAIL}">{EMAIL}</a></li>
                        <li><i class="fas fa-code" aria-hidden="true"></i><span>Site developer: <a href="{LINKEDIN}" target="_blank" rel="noopener">Owais Khawaja</a> &middot; <a href="https://wa.me/{DEVELOPER_WHATSAPP}" target="_blank" rel="noopener">WhatsApp {DEVELOPER_WHATSAPP_DISPLAY}</a></span></li>
                    </ul>
                </div>
                <nav class="footer-index" aria-label="PVDesk site index">
                    <p class="footer-index-title">Explore PVDesk</p>
                    <div class="footer-all-links">
                        <a href="services.html">Solar services hub</a>
                        <a href="solar-panel-cleaning.html">Solar panel cleaning</a>
                        <a href="inverter-cleaning.html">Inverter cleaning</a>
                        <a href="mc4-connector-replacement.html">MC4 connector replacement</a>
                        <a href="solar-fault-diagnosis.html">Solar fault diagnosis</a>
                        <a href="solar-maintenance-plan.html">Annual maintenance plan</a>
                        <a href="solar-design-review.html">Solar design review</a>
                        <a href="work-with-us.html">Design &amp; engineering support</a>
                        <a href="load-calculator.html">Solar Load Calculator</a>
                        <a href="pv-sizing-calculator.html">PV Array Sizing Calculator</a>
                        <a href="battery-calculator.html">Battery Bank Sizing</a>
                        <a href="calculators.html">All calculators</a>
                        <a href="solar-design-basics.html">How to Design a PV System</a>
                        <a href="solar-tilt-angle-guide.html">Tilt Angle &amp; Azimuth</a>
                        <a href="solar-string-sizing-guide.html">String Sizing</a>
                        <a href="solar-cable-sizing-guide.html">Cable Sizing</a>
                        <a href="solar-mounting-structures-guide.html">Mounting Structures</a>
                        <a href="wind-load-solar-mounting.html">Wind Load &amp; Uplift</a>
                        <a href="battery-bank-sizing-guide.html">Battery Bank Sizing Guide</a>
                        <a href="solar-site-survey-checklist.html">Site Survey Checklist</a>
                        <a href="design-guides.html">All design guides</a>
                        <a href="blog.html">PVDesk Blog</a>
                        <a href="solar-glossary.html">Solar Glossary</a>
                        <a href="feed.xml">Blog RSS feed</a>
                        <a href="about.html">About PVDesk</a>
                        <a href="contact.html">Contact</a>
                        <a href="privacy-policy.html">Privacy Policy</a>
                        <a href="terms.html">Terms of Use</a>
                        <a href="disclaimer.html">Engineering Disclaimer</a>
                    </div>
                </nav>
            </div>
        </div>
        <div class="footer-bottom">
            <div class="container">
                <div class="footer-bottom-inner">
                    <p class="mb-0">&copy; <span id="footer-year">2026</span> PVDesk. All rights reserved.</p>
                    <p class="mb-0 footer-note">Independent solar engineering resource / English / Worldwide</p>
                    <p class="mb-0 footer-credit">Built by <a href="{LINKEDIN}" target="_blank" rel="noopener">{AUTHOR}</a></p>
                </div>
            </div>
        </div>
    </footer>
    <!-- Footer End -->
"""


def floating(active: str) -> str:
    calc_active = ' class="mob-action mob-action-active"' if active == "calculators" else ' class="mob-action"'
    return f"""    <!-- Floating WhatsApp (desktop and tablet) -->
    <a href="https://wa.me/{WHATSAPP}?text=Hello%20PVDesk%2C%20I%20have%20a%20solar%20design%20question." target="_blank" rel="noopener" class="whatsapp-float" aria-label="Chat with PVDesk on WhatsApp">
        <i class="fab fa-whatsapp" aria-hidden="true"></i>
    </a>

    <!-- Back to Top -->
    <a href="#" class="back-to-top" aria-label="Back to top"><i class="fas fa-arrow-up" aria-hidden="true"></i></a>

    <!-- Mobile Action Bar -->
    <nav class="mobile-action-bar" aria-label="Quick actions">
        <a class="mob-action" href="tel:{PHONE_TEL}"><i class="fas fa-phone-alt" aria-hidden="true"></i><span>Call</span></a>
        <a class="mob-action mob-action-wa" href="https://wa.me/{WHATSAPP}?text=Hello%20PVDesk%2C%20I%20have%20a%20solar%20design%20question." target="_blank" rel="noopener"><i class="fab fa-whatsapp" aria-hidden="true"></i><span>WhatsApp</span></a>
        <a{calc_active} href="calculators.html"><i class="fas fa-calculator" aria-hidden="true"></i><span>Calculators</span></a>
        <a class="mob-action mob-action-accent" href="design-guides.html"><i class="fas fa-book-open" aria-hidden="true"></i><span>Guides</span></a>
    </nav>

    <!-- Cookie notice -->
    <div id="cookie-banner" class="cookie-banner" role="region" aria-label="Cookie notice">
        <div class="cookie-inner">
            <p class="mb-0">PVDesk uses essential cookies to work and may use analytics or advertising cookies
                (including Google AdSense) to keep the tools free. See our <a href="privacy-policy.html">Privacy Policy</a>.</p>
            <div class="cookie-actions">
                <button id="cookie-accept" class="btn btn-accent btn-sm cookie-btn" type="button">Got it</button>
            </div>
        </div>
    </div>
"""


def scripts(extra_scripts: str = "") -> str:
    base = f"""    <!-- JavaScript Libraries -->
    <script src="https://code.jquery.com/jquery-3.7.1.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/js/bootstrap.bundle.min.js"></script>

    <!-- PVDesk scripts -->
    <script src="assets/js/main.js"></script>
    <script src="assets/js/enquiry-form.js"></script>
"""
    if extra_scripts:
        base += extra_scripts.rstrip() + "\n"
    return base


RELATED_READING = {
    "solar-design-basics.html": [
        "dc-ac-ratio-solar-design",
        "solar-system-size-kwh-to-kwp",
        "solar-performance-ratio-guide",
    ],
    "solar-tilt-angle-guide.html": [
        "solar-irradiance-vs-peak-sun-hours",
        "east-west-solar-array-layout",
        "solar-ground-mount-spacing",
    ],
    "solar-string-sizing-guide.html": [
        "solar-inverter-sizing-guide",
        "solar-string-fusing-guide",
        "solar-panel-temperature-coefficient",
    ],
    "solar-cable-sizing-guide.html": [
        "solar-dc-cable-voltage-drop",
        "solar-mc4-connector-safety",
        "solar-surge-protection-guide",
    ],
    "solar-mounting-structures-guide.html": [
        "rooftop-solar-rail-sizing",
        "flat-roof-solar-ballast-design",
        "solar-structure-corrosion-galvanizing",
    ],
    "wind-load-solar-mounting.html": [
        "solar-panel-wind-uplift-roof-zones",
        "rooftop-solar-rail-sizing",
        "solar-carport-structure-design",
    ],
    "battery-bank-sizing-guide.html": [
        "solar-battery-depth-of-discharge",
        "lfp-vs-nmc-solar-battery",
        "lead-acid-vs-lithium-solar-storage",
    ],
    "solar-site-survey-checklist.html": [
        "solar-shading-analysis-guide",
        "solar-roof-hook-installation",
        "solar-panel-count-roof-area",
    ],
}


def _auto_breadcrumb(page: dict) -> str:
    """Generate BreadcrumbList JSON-LD for pages that do not define one."""
    label = page.get("crumb") or page["title"].split(" | ")[0].split(" – ")[0]
    items = [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {
            "@type": "ListItem",
            "position": 2,
            "name": label,
            "item": page_canonical(page),
        },
    ]
    return _json_ld(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": items,
        }
    )


def _related_reading_section(page: dict, posts: list[dict]) -> str:
    slugs = RELATED_READING.get(page["slug"])
    if not slugs:
        return ""
    by_slug = {post["slug"]: post for post in posts}
    picked = [by_slug[slug] for slug in slugs if slug in by_slug]
    if not picked:
        return ""
    notes = "\n".join(blog_lib.note_html(post) for post in picked)
    return f"""
    <!-- Related reading Start -->
    <section class="section-pad related-reading" aria-labelledby="related-reading-heading">
        <div class="container">
            <div class="section-head">
                <div>
                    <h2 id="related-reading-heading">Field notes on this topic</h2>
                </div>
                <a href="blog.html" class="text-link">Browse all {len(posts)} articles<i class="fas fa-arrow-right" aria-hidden="true"></i></a>
            </div>
            <div class="home-notes">
{notes}
            </div>
        </div>
    </section>
    <!-- Related reading End -->
"""


def build_page(page: dict, posts: list[dict] | None = None) -> str:
    fragment_path = PAGES_DIR / page["slug"]
    fragment = fragment_path.read_text().rstrip()
    if page["slug"] == "blog.html" and posts is not None:
        fragment = blog_lib.expand_index_fragment(fragment, posts)
    elif page["slug"] == "index.html" and posts is not None:
        fragment = blog_lib.expand_home_fragment(fragment, posts)
    if posts is not None:
        fragment += _related_reading_section(page, posts)

    extra_head = ""
    extra_scripts = ""
    # Optional front-matter style comments inside fragment:
    # <!--HEAD-->...<!--/HEAD--> and <!--SCRIPTS-->...<!--/SCRIPTS-->
    if "<!--HEAD-->" in fragment:
        start = fragment.index("<!--HEAD-->") + len("<!--HEAD-->")
        end = fragment.index("<!--/HEAD-->")
        extra_head = fragment[start:end].strip("\n")
        fragment = fragment[:start - len("<!--HEAD-->")] + fragment[end + len("<!--/HEAD-->"):]
    if "<!--SCRIPTS-->" in fragment:
        start = fragment.index("<!--SCRIPTS-->") + len("<!--SCRIPTS-->")
        end = fragment.index("<!--/SCRIPTS-->")
        extra_scripts = fragment[start:end].strip("\n")
        fragment = fragment[:start - len("<!--SCRIPTS-->")] + fragment[end + len("<!--/SCRIPTS-->"):]

    if page["slug"] != "index.html" and "BreadcrumbList" not in extra_head:
        extra_head = (extra_head + "\n" + _auto_breadcrumb(page)).strip("\n")

    active = page.get("active", "none")
    html_out = (
        head(page, extra_head)
        + "<body>\n"
        + '    <a class="skip-link" href="#main-content">Skip to main content</a>\n'
        + topbar()
        + "\n"
        + navbar(active)
        + "\n"
        + '    <main id="main-content" tabindex="-1">\n'
        + fragment
        + "\n    </main>\n\n"
        + footer()
        + "\n"
        + floating(active)
        + "\n\n"
        + scripts(extra_scripts)
        + "</body>\n\n</html>\n"
    )
    return html_out


def build_sitemap(posts: list[dict]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for page in PAGES:
        if not page.get("sitemap", True):
            continue
        loc = page_canonical(page)
        lines += [
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{page.get('lastmod', LASTMOD)}</lastmod>",
            f"    <changefreq>{page['changefreq']}</changefreq>",
            f"    <priority>{page['priority']}</priority>",
            "  </url>",
        ]
    for post in posts:
        lines += [
            "  <url>",
            f"    <loc>{post_canonical(post)}</loc>",
            f"    <lastmod>{post.get('modified', post.get('published', LASTMOD))}</lastmod>",
            "    <changefreq>monthly</changefreq>",
            "    <priority>0.7</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def _display_date(date_str: str) -> str:
    d = dt.date.fromisoformat(date_str)
    return f"{d.day} {d.strftime('%b %Y')}"


def _json_ld(data: dict) -> str:
    pretty = json.dumps(data, ensure_ascii=False, indent=2).replace("\n", "\n    ")
    return f'    <script type="application/ld+json">\n    {pretty}\n    </script>'


def _related_posts(post: dict, posts: list[dict]) -> list[dict]:
    same = [
        p
        for p in posts
        if p["category_slug"] == post["category_slug"] and p["slug"] != post["slug"]
    ]
    others = [
        p
        for p in posts
        if p["category_slug"] != post["category_slug"] and p["slug"] != post["slug"]
    ]
    return (same + others)[:3]


def _category_posts(post: dict, posts: list[dict], limit: int = 6) -> list[dict]:
    return [
        p
        for p in posts
        if p["category_slug"] == post["category_slug"] and p["slug"] != post["slug"]
    ][:limit]


def build_post_page(post: dict, posts: list[dict]) -> str:
    """Render one blog article wrapped in the shared PVDesk layout."""
    body_html, toc, faq = blog_lib.render_post_body(post["body"])
    slug = f"{post['slug']}.html"
    canonical = post_canonical(post)
    reading_words = len(blog_lib.strip_tags(body_html).split())
    image_dims = blog_lib.image_dimensions(post["image"]) or (1200, 800)
    page = {
        "slug": slug,
        "out": f"blogs/{slug}",
        "url": post_url(post),
        "title": post["title"] + " | PVDesk",
        "description": post["description"],
        "keywords": post["keywords"],
        "og_type": "article",
        "og_image": CATEGORY_OG.get(post["category_slug"], DEFAULT_OG),
        "og_image_alt": f"PVDesk blog, {post['category_label']}: {post['title']}",
        "author": "PVDesk Engineering",
        "published": post["published"],
        "modified": post.get("modified", post["published"]),
        "section": post["category_label"],
    }
    extra_head = _json_ld(
        {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "@id": canonical + "#article",
            "headline": post["title"],
            "description": post["description"],
            "datePublished": post["published"],
            "dateModified": post.get("modified", post["published"]),
            "inLanguage": "en",
            "articleSection": post["category_label"],
            "keywords": post["keywords"],
            "wordCount": reading_words,
            "timeRequired": f"PT{post['read_time']}M",
            "author": {
                "@type": "Organization",
                "name": "PVDesk Engineering",
                "url": f"{SITE}/about.html#editorial-standards",
            },
            "publisher": {"@id": f"{SITE}/#organization"},
            "isPartOf": {
                "@type": "Blog",
                "@id": f"{SITE}/blogs/#blog",
                "name": "PVDesk Blog",
                "url": f"{SITE}/blogs/",
            },
            "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
            "image": {
                "@type": "ImageObject",
                "url": f"{SITE}/{CATEGORY_OG.get(post['category_slug'], DEFAULT_OG)}",
                "width": 1200,
                "height": 630,
            },
        }
    ) + "\n" + _json_ld(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": "Blog",
                    "item": f"{SITE}/blogs/",
                },
                {"@type": "ListItem", "position": 3, "name": post["title"], "item": canonical},
            ],
        }
    )
    if faq:
        extra_head += "\n" + _json_ld(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": question,
                        "acceptedAnswer": {"@type": "Answer", "text": answer},
                    }
                    for question, answer in faq
                ],
            }
        )

    index = next((i for i, p in enumerate(posts) if p["slug"] == post["slug"]), 0)
    prev_post = posts[index - 1] if index> 0 else None
    next_post = posts[index + 1] if index + 1 < len(posts) else None

    toc_html = ""
    if toc:
        items = "".join(
            f'<li><a href="#{anchor}">{esc(label)}</a></li>' for anchor, label in toc
        )
        toc_html = (
            '                    <nav class="toc" aria-label="Table of contents">\n'
            '                        <p class="toc-title">In this article</p>\n'
            f"                        <ol>{items}</ol>\n"
            "                    </nav>\n"
        )

    caption_html = (
        f"<figcaption>{esc(post['image_caption'])}</figcaption>"
        if post.get("image_caption")
        else ""
    )

    related_cards = []
    for item in _related_posts(post, posts):
        related_cards.append(
            f'''                        <div class="col-md-4">
                            <article class="guide-card">
                                <a href="{item['slug']}.html" class="guide-card-media">
                                    <img src="{item['image']}" alt="{esc(item['image_alt'])}" loading="lazy" width="600" height="400">
                                </a>
                                <div class="guide-card-body">
                                    <h3><a href="{item['slug']}.html">{esc(item['title'])}</a></h3>
                                    <p>{esc(item['description'])}</p>
                                    <div class="blog-card-foot">
                                        <span class="blog-read-time">{esc(item['category_label'])} / {item['read_time']} min read</span>
                                        <a class="guide-more" href="{item['slug']}.html">Read article<i class="fas fa-arrow-right" aria-hidden="true"></i></a>
                                    </div>
                                </div>
                            </article>
                        </div>'''
        )
    related_html = "\n".join(related_cards)

    category_box = ""
    category_posts = _category_posts(post, posts)
    if category_posts:
        category_links = "\n".join(
            f'                            <li><a href="{item["slug"]}.html">{esc(item["title"])}</a></li>'
            for item in category_posts
        )
        category_box = f'''                    <div class="sidebar-box">
                        <h4>More in {esc(post['category_label'])}</h4>
                        <ul class="sidebar-links">
{category_links}
                        </ul>
                        <a class="guide-more d-inline-block mt-3" href="blog.html?category={post['category_slug']}">View all {esc(post['category_label'])}<i class="fas fa-arrow-right ms-2"></i></a>
                    </div>
'''

    pager = ""
    if prev_post or next_post:
        prev_html = (
            f'<a class="blog-pager-link" href="{prev_post["slug"]}.html"><span><i class="fas fa-arrow-left me-2"></i>Previous</span>{esc(prev_post["title"])}</a>'
            if prev_post
            else "<span></span>"
        )
        next_html = (
            f'<a class="blog-pager-link text-md-end" href="{next_post["slug"]}.html"><span>Next<i class="fas fa-arrow-right ms-2"></i></span>{esc(next_post["title"])}</a>'
            if next_post
            else "<span></span>"
        )
        pager = f'''                    <nav class="blog-pager" aria-label="More articles">
                        {prev_html}
                        {next_html}
                    </nav>
'''

    fragment = f"""    <!-- Page Header Start -->
    <div class="page-header">
        <img src="{CATEGORY_HEADER.get(post['category_slug'], 'assets/img/header-array.svg')}" class="page-header-bg" alt="" width="800" height="520">
        <div class="container py-5">
            <div class="py-lg-4 py-xl-5">
                <nav aria-label="breadcrumb">
                    <ol class="breadcrumb mb-0">
                        <li class="breadcrumb-item"><a href="index.html" class="text-white-50">Home</a></li>
                        <li class="breadcrumb-item"><a href="blog.html" class="text-white-50">Blog</a></li>
                        <li class="breadcrumb-item active" aria-current="page">{esc(post['category_label'])}</li>
                    </ol>
                </nav>
                <h1 class="display-4 text-white mt-3 mb-3">{esc(post['title'])}</h1>
                <div class="article-meta mt-4">
                    <span><i class="fas fa-folder-open"></i><a href="blog.html?category={post['category_slug']}" class="text-white-50">{esc(post['category_label'])}</a></span>
                    <span><i class="fas fa-clock"></i>{post['read_time']} min read</span>
                    <span><i class="fas fa-calendar-alt"></i>Published {_display_date(post['published'])}</span>
                    <span><i class="fas fa-check-circle"></i>Reviewed by <a href="about.html#editorial-standards" class="text-white-50">PVDesk Engineering</a></span>
                </div>
            </div>
        </div>
    </div>
    <!-- Page Header End -->

    <!-- Article Start -->
    <div class="container-xxl py-5">
        <div class="container">
            <div class="row g-5">
                <div class="col-lg-8">
                    <div class="answer-box">
                        <span class="answer-label">Quick Answer</span>
                        <p class="mb-0">{blog_lib.render_inline(post['quick_answer'])}</p>
                    </div>

{toc_html}                    <article class="article-body">
                        <figure>
                            <img src="{post['image']}" alt="{esc(post['image_alt'])}" loading="lazy" decoding="async" width="{image_dims[0]}" height="{image_dims[1]}">
                            {caption_html}
                        </figure>

{body_html}
                    </article>

                    <div class="blog-author-box">
                        <div class="blog-author-mark" aria-hidden="true"><i class="fas fa-drafting-compass"></i></div>
                        <div>
                            <p class="blog-author-name mb-1">PVDesk Engineering</p>
                            <p class="mb-0">Practical solar design, mounting structure and battery engineering notes,
                                checked against the formulas and assumptions in our <a href="about.html#editorial-standards">editorial standards</a>.
                                Spotted an error or have a question? <a href="contact.html">Get in touch</a>.</p>
                        </div>
                    </div>

                    <div class="blog-related mt-5">
                        <h2 class="mb-4">Related articles</h2>
                        <div class="row g-4">
{related_html}
                        </div>
                    </div>

{pager}                </div>

                <aside class="col-lg-4">
                    <div class="blog-sidebar">
                    <div class="sidebar-box">
                        <h4>Free Solar Calculators</h4>
                        <ul class="sidebar-links">
                            <li><a href="load-calculator.html">Solar Load Calculator</a></li>
                            <li><a href="pv-sizing-calculator.html">PV Array Sizing Calculator</a></li>
                            <li><a href="battery-calculator.html">Battery Bank Sizing Calculator</a></li>
                            <li><a href="calculators.html">All calculators</a></li>
                        </ul>
                    </div>
{category_box}                    <div class="sidebar-box">
                        <h4>Core Design Guides</h4>
                        <ul class="sidebar-links">
                            <li><a href="solar-design-basics.html">How to Design a Grid-Tied PV System</a></li>
                            <li><a href="solar-tilt-angle-guide.html">Optimum Tilt Angle &amp; Azimuth</a></li>
                            <li><a href="solar-string-sizing-guide.html">String Sizing &amp; MPPT Limits</a></li>
                            <li><a href="solar-mounting-structures-guide.html">Solar Mounting Structures</a></li>
                            <li><a href="wind-load-solar-mounting.html">Wind Load &amp; Uplift</a></li>
                            <li><a href="solar-glossary.html">Solar Glossary: 50 terms</a></li>
                        </ul>
                    </div>
                    <div class="sidebar-box sidebar-cta">
                        <h4>Need a design review?</h4>
                        <p>Planning a PV system and want a second pair of eyes on the sizing, structure or electrical design?</p>
                        <a href="work-with-us.html" class="btn btn-accent px-3 py-2">Work With Us<i class="fas fa-arrow-right ms-2"></i></a>
                    </div>
                    </div>
                </aside>
            </div>
        </div>
    </div>
    <!-- Article End -->
"""
    return (
        head(page, extra_head)
        + "<body>\n"
        + '    <a class="skip-link" href="#main-content">Skip to main content</a>\n'
        + topbar()
        + "\n"
        + navbar("blog")
        + "\n"
        + '    <main id="main-content" tabindex="-1">\n'
        + fragment
        + "\n    </main>\n\n"
        + footer()
        + "\n"
        + floating("blog")
        + "\n\n"
        + scripts("")
        + "</body>\n\n</html>\n"
    )


def _rfc822(date_str: str) -> str:
    d = dt.date.fromisoformat(date_str)
    return dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")


def build_feed(posts: list[dict]) -> str:
    latest = max((post.get("modified", post["published"]) for post in posts), default=LASTMOD)
    items = []
    for post in posts:
        link = post_canonical(post)
        items.append(
            "    <item>\n"
            f"      <title>{html.escape(post['title'], quote=False)}</title>\n"
            f"      <link>{link}</link>\n"
            f'      <guid isPermaLink="true">{link}</guid>\n'
            f"      <pubDate>{_rfc822(post['published'])}</pubDate>\n"
            f"      <category>{html.escape(post['category_label'], quote=False)}</category>\n"
            f"      <description>{html.escape(post['description'], quote=False)}</description>\n"
            "    </item>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>PVDesk Blog: Solar Design, Structures &amp; Calculators</title>\n"
        f"    <link>{SITE}/blogs/</link>\n"
        f'    <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml" />\n'
        "    <description>Practical solar engineering articles on PV design, mounting structures, batteries, cable protection, system planning, solar basics and troubleshooting.</description>\n"
        "    <language>en</language>\n"
        f"    <lastBuildDate>{_rfc822(latest)}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def build_llms_txt(posts: list[dict]) -> str:
    """Curated Markdown map of PVDesk for AI agents and answer engines."""
    by_slug = {page["slug"]: page for page in PAGES}

    def ptitle(slug: str) -> str:
        return by_slug[slug]["title"].split(" | ")[0].split(" – ")[0]

    lines = [
        "# PVDesk",
        "",
        "> Solar design, structures, maintenance and calculators. Free browser-based solar calculators, original engineering guides and practical maintenance services for homeowners, solar engineers, installers, students and EPC teams worldwide.",
        "",
        "PVDesk is an independent English-language solar engineering resource. Its calculators run entirely in the browser and show the formulas they use. Its guides and blog articles cover PV system sizing, solar basics, tilt and shading, string and cable sizing, mounting structures, wind loading, battery banks, protection and maintenance. Its services cover independent design reviews and maintenance coordination for panel cleaning, inverter cleaning, MC4 connector replacement, fault diagnosis and annual inspections.",
        "",
        "Key facts:",
        "- Site: https://pvdesk.website",
        "- Language: English",
        "- Audience: homeowners, solar engineers, installers, students, EPC teams; worldwide",
        "- Contact: hello@pvdesk.website | Phone / WhatsApp +92 317 1084016",
        "- Builder and site developer: Owais Khawaja | LinkedIn https://www.linkedin.com/in/the-mohammad-owais/ | WhatsApp +92 348 5768439",
        "- Editorial standards and corrections: https://pvdesk.website/about/#editorial-standards",
        "- Calculators are planning and study tools, not a substitute for a site-specific design by a qualified engineer.",
        "",
        "## Core pages",
        f"- [Home]({SITE}/): overview and links to all tools, guides and services",
        f"- [Solar Calculators]({SITE}/calculators/): the three free tools and formulas",
        f"- [Design Guides]({SITE}/guides/): eight in-depth engineering guides",
        f"- [PVDesk Blog]({SITE}/blogs/): {len(posts)} focused articles across {len(blog_lib.CATEGORIES)} categories",
        f"- [Services]({SITE}/services/): design review and maintenance & repair services",
        f"- [Solar Glossary]({SITE}/glossary/): plain-English definitions of 50 PV design terms",
        f"- [About PVDesk]({SITE}/about/): purpose, editorial standards and who it serves",
        f"- [Contact]({SITE}/contact/): questions, corrections and service enquiries",
        f"- [Work With Us]({SITE}/services/work-with-us.html): design reviews and engineering support",
        "",
        "## Services and maintenance",
    ]
    service_slugs = [
        "solar-design-review.html",
        "solar-panel-cleaning.html",
        "inverter-cleaning.html",
        "mc4-connector-replacement.html",
        "solar-fault-diagnosis.html",
        "solar-maintenance-plan.html",
        "work-with-us.html",
    ]
    for slug in service_slugs:
        page = by_slug[slug]
        lines.append(f"- [{ptitle(slug)}]({SITE}{page_url(page)}): {page['description']}")
    lines += [
        "",
        "## Free calculators",
    ]
    for slug in ("load-calculator.html", "pv-sizing-calculator.html", "battery-calculator.html"):
        page = by_slug[slug]
        lines.append(f"- [{ptitle(slug)}]({SITE}{page_url(page)}): {page['description']}")
    lines += ["", "## In-depth guides"]
    for slug in (
        "solar-design-basics.html",
        "solar-tilt-angle-guide.html",
        "solar-string-sizing-guide.html",
        "solar-cable-sizing-guide.html",
        "solar-mounting-structures-guide.html",
        "wind-load-solar-mounting.html",
        "battery-bank-sizing-guide.html",
        "solar-site-survey-checklist.html",
    ):
        page = by_slug[slug]
        lines.append(f"- [{ptitle(slug)}]({SITE}{page_url(page)}): {page['description']}")
    lines += ["", "## Blog articles"]
    for category_slug, category_label in blog_lib.CATEGORIES:
        cat_posts = [post for post in posts if post["category_slug"] == category_slug]
        if not cat_posts:
            continue
        lines += ["", f"### {category_label}"]
        for post in cat_posts:
            lines.append(f"- [{post['title']}]({post_canonical(post)}): {post['description']}")
    lines += [
        "",
        "## RSS",
        "- [PVDesk Blog feed](https://pvdesk.website/feed.xml)",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    posts = blog_lib.load_posts()
    redirects = build_redirects(posts)

    for page in PAGES:
        fragment_path = PAGES_DIR / page["slug"]
        if not fragment_path.exists():
            print(f"skip (no fragment): {page['slug']}")
            continue
        out = finalize_html(build_page(page, posts), posts)
        if page["slug"] == "404.html":
            out = add_legacy_redirects(out, redirects)
        out_path = ROOT / page_out(page)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(out, encoding="utf-8")
        print(f"built {page_out(page)} ({len(out):,} bytes)")

    for post in posts:
        out = finalize_html(build_post_page(post, posts), posts)
        out_path = ROOT / "blogs" / f"{post['slug']}.html"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(out, encoding="utf-8")
        print(f"built blogs/{post['slug']}.html ({len(out):,} bytes)")

    print(f"injected {len(redirects)} legacy redirects into 404.html")

    (ROOT / "sitemap.xml").write_text(build_sitemap(posts), encoding="utf-8")
    print(f"built sitemap.xml with {len(posts)} blog posts")
    (ROOT / "feed.xml").write_text(build_feed(posts), encoding="utf-8")
    print("built feed.xml")
    (ROOT / "llms.txt").write_text(build_llms_txt(posts), encoding="utf-8")
    print("built llms.txt")


if __name__ == "__main__":
    main()
