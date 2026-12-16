#!/usr/bin/env python3
"""PVDesk static site builder.

Wraps HTML body fragments in tools/pages/*.html with the shared head, topbar,
navigation, footer, floating contact controls and scripts, then writes the
final .html files to the repository root.

Usage:
    python3 tools/build.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = Path(__file__).resolve().parent / "pages"

SITE = "https://pvdesk.website"
BRAND = "PVDesk"
TAGLINE = "Solar design, structures and calculators"
PHONE_DISPLAY = "0317 1084016"
PHONE_TEL = "+923171084016"
WHATSAPP = "923171084016"
WHATSAPP_DISPLAY = "+92 317 1084016"
EMAIL = "hello@pvdesk.website"

# slug (file name), title, description, keywords, priority, changefreq, active nav id
PAGES = [
    dict(
        slug="index.html",
        title="PVDesk – Solar Design, Structure & Calculators",
        description="PVDesk is a free solar engineering resource for homeowners, engineers, installers, students and EPC teams: practical design guides, mounting structure knowledge and working calculators for PV systems.",
        keywords="solar design, solar calculators, pv sizing calculator, solar mounting structures, solar engineering, solar load calculator, battery sizing, solar tilt angle, string sizing",
        priority="1.0",
        changefreq="weekly",
        active="home",
    ),
    dict(
        slug="calculators.html",
        title="Solar Calculators – Load, PV Array & Battery Sizing | PVDesk",
        description="Free solar engineering calculators: appliance load and consumption, PV array sizing with peak sun hours, and battery bank sizing with depth of discharge and autonomy.",
        keywords="solar calculator, solar load calculator, pv array sizing calculator, battery bank calculator, solar system sizing",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
    ),
    dict(
        slug="load-calculator.html",
        title="Solar Load Calculator – Appliance Load & System Size | PVDesk",
        description="Add your appliances to estimate connected load, daily and monthly energy use, the solar system size you need and optional battery storage. Free, instant and no sign-up.",
        keywords="solar load calculator, appliance load calculator, solar system size calculator, kwh calculator, solar panel calculator",
        priority="0.9",
        changefreq="monthly",
        active="calculators",
    ),
    dict(
        slug="pv-sizing-calculator.html",
        title="PV Array Sizing Calculator – Panel Count & Output | PVDesk",
        description="Calculate the solar array capacity, number of panels, approximate module area and expected daily, monthly and annual generation from your energy use and peak sun hours.",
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
        description="Practical, original guides on solar PV design, string sizing, cable selection, tilt angles, mounting structures, wind loading and site surveys for engineers and installers.",
        keywords="solar design guide, solar pv design, solar engineering articles, solar installation guide, pv system design",
        priority="0.8",
        changefreq="weekly",
        active="guides",
    ),
    dict(
        slug="solar-design-basics.html",
        title="How to Design a Grid-Tied Solar PV System: Step by Step | PVDesk",
        description="A practical step-by-step guide to designing a grid-tied solar PV system: load assessment, array sizing, inverter selection, string design, DC/AC ratio and production estimates, with a worked example.",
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
        description="Learn how to size solar strings correctly: module Voc and temperature coefficients, cold-weather voltage checks, MPPT window, parallel strings and worked examples.",
        keywords="solar string sizing, string voltage calculator, voc temperature coefficient, mppt voltage window, solar panel string design",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-cable-sizing-guide.html",
        title="Solar Cable Sizing Guide: Current, Voltage Drop & Protection | PVDesk",
        description="How to size DC and AC solar cables: current-carrying capacity, 1.25 safety factor, voltage drop calculations, connector and protection basics with worked examples.",
        keywords="solar cable sizing, dc cable size solar, voltage drop calculator solar, solar cable current capacity, pv wire sizing",
        priority="0.8",
        changefreq="monthly",
        active="design",
    ),
    dict(
        slug="solar-mounting-structures-guide.html",
        title="Solar Mounting Structures: Types, Materials & Design | PVDesk",
        description="A practical guide to solar mounting structures: roof rails, ballasted flat-roof, ground-mount and elevated systems, materials, corrosion, waterproofing and structural design checks.",
        keywords="solar mounting structures, solar mounting system types, ground mount solar structure, rooftop solar structure design, solar racking",
        priority="0.8",
        changefreq="monthly",
        active="structures",
    ),
    dict(
        slug="wind-load-solar-mounting.html",
        title="Wind Load on Solar Mounting Structures: Uplift & Design Checks | PVDesk",
        description="Understand wind load on solar mounting structures: basic wind pressure, roof zones, uplift and ballast checks, worked example and common design mistakes.",
        keywords="wind load solar mounting, solar panel wind uplift, ballast calculation solar, roof wind zones solar, solar structure design",
        priority="0.8",
        changefreq="monthly",
        active="structures",
    ),
    dict(
        slug="battery-bank-sizing-guide.html",
        title="How to Size a Solar Battery Bank: kWh, DoD & Autonomy | PVDesk",
        description="A step-by-step guide to sizing a solar battery bank: daily energy, autonomy days, depth of discharge, efficiency, C-rate and a worked example with lithium and lead-acid comparisons.",
        keywords="how to size battery bank, solar battery sizing, depth of discharge, battery autonomy, battery c rate solar",
        priority="0.8",
        changefreq="monthly",
        active="guides",
    ),
    dict(
        slug="solar-site-survey-checklist.html",
        title="Solar Site Survey Checklist for Installers & Engineers | PVDesk",
        description="A practical solar site survey checklist covering roof condition, orientation, shading, structural checks, electrical access, metering and documentation before you design.",
        keywords="solar site survey checklist, rooftop solar survey, solar site assessment, shading survey, solar installation checklist",
        priority="0.8",
        changefreq="monthly",
        active="guides",
    ),
    dict(
        slug="about.html",
        title="About PVDesk – Solar Design, Structure & Calculators",
        description="PVDesk is an independent solar engineering resource publishing original design guides, mounting structure explainers and free calculators for a worldwide audience.",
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
        active="work",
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
        description="PVDesk's calculators and guides provide general educational estimates only and are not a substitute for professional engineering design or local code compliance.",
        keywords="pvdesk disclaimer, solar calculator disclaimer, engineering disclaimer",
        priority="0.3",
        changefreq="yearly",
        active="none",
    ),
    dict(
        slug="404.html",
        title="Page Not Found | PVDesk",
        description="The page you were looking for could not be found on PVDesk.",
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


def head(page: dict, extra_head: str = "") -> str:
    slug = page["slug"]
    canonical = f"{SITE}/" + ("" if slug == "index.html" else slug)
    og_image = f"{SITE}/img/carousel-2.jpg"
    title = esc(page["title"])
    description = esc(page["description"])
    keywords = esc(page.get("keywords", ""))
    robots = esc(page.get("robots", "index, follow, max-image-preview:large"))
    base_tag = '\n    <base href="/">' if page.get("base") else ""

    return f"""<!DOCTYPE html>
<html lang="en">

<head>{base_tag}
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="{keywords}">
    <meta name="author" content="PVDesk">
    <meta name="robots" content="{robots}">
    <link rel="canonical" href="{canonical}">

    <!-- Open Graph / social -->
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="PVDesk">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:locale" content="en_US">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="twitter:image" content="{og_image}">

    <!-- Favicon -->
    <link rel="icon" href="img/favicon.svg" type="image/svg+xml">
    <link rel="icon" href="img/favicon.ico" sizes="any">
    <link rel="apple-touch-icon" href="img/logo-192.png">

    <!-- Google Web Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;500;600&amp;family=Roboto:wght@500;700;900&amp;display=swap" rel="stylesheet">

    <!-- Icon Font Stylesheet -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.10.0/css/all.min.css" rel="stylesheet">

    <!-- Libraries Stylesheet -->
    <link href="lib/animate/animate.min.css" rel="stylesheet">

    <!-- Bootstrap + PVDesk stylesheet -->
    <link href="css/bootstrap.min.css" rel="stylesheet">
    <link href="css/style.css" rel="stylesheet">

    <!-- Google AdSense: after approval, paste your AdSense verification / ad code here -->

    <script type="application/ld+json">
    {{
      "@context": "https://schema.org",
      "@graph": [
        {{
          "@type": "Organization",
          "@id": "{SITE}/#organization",
          "name": "PVDesk",
          "url": "{SITE}/",
          "logo": "{SITE}/img/logo-512.png",
          "description": "Solar design, structures and calculators for engineers, installers, students and homeowners.",
          "email": "{EMAIL}",
          "telephone": "{PHONE_TEL}",
          "contactPoint": {{
            "@type": "ContactPoint",
            "telephone": "{PHONE_TEL}",
            "contactType": "customer support",
            "availableLanguage": "English"
          }}
        }},
        {{
          "@type": "WebSite",
          "@id": "{SITE}/#website",
          "url": "{SITE}/",
          "name": "PVDesk",
          "description": "Solar design, structures and calculators",
          "publisher": {{ "@id": "{SITE}/#organization" }},
          "inLanguage": "en"
        }}
      ]
    }}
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
                <img src="img/logo-mark.svg" alt="" width="40" height="40">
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
                    <li class="nav-item"><a href="design-guides.html" class="nav-link{act({'guides'})}">Guides</a></li>
                    <li class="nav-item dropdown">
                        <a href="design-guides.html" class="nav-link dropdown-toggle{act({'design'})}" role="button" data-bs-toggle="dropdown" aria-expanded="false">Design</a>
                        <div class="dropdown-menu bg-light m-0">
                            <a class="dropdown-item" href="solar-design-basics.html">PV System Design Basics</a>
                            <a class="dropdown-item" href="solar-tilt-angle-guide.html">Tilt Angle &amp; Azimuth</a>
                            <a class="dropdown-item" href="solar-string-sizing-guide.html">String Sizing</a>
                            <a class="dropdown-item" href="solar-cable-sizing-guide.html">Cable Sizing</a>
                        </div>
                    </li>
                    <li class="nav-item dropdown">
                        <a href="solar-mounting-structures-guide.html" class="nav-link dropdown-toggle{act({'structures'})}" role="button" data-bs-toggle="dropdown" aria-expanded="false">Structures</a>
                        <div class="dropdown-menu bg-light m-0">
                            <a class="dropdown-item" href="solar-mounting-structures-guide.html">Mounting Structures Guide</a>
                            <a class="dropdown-item" href="wind-load-solar-mounting.html">Wind Load &amp; Uplift</a>
                        </div>
                    </li>
                    <li class="nav-item"><a href="about.html" class="nav-link{act({'about'})}">About</a></li>
                    <li class="nav-item"><a href="contact.html" class="nav-link{act({'contact'})}">Contact</a></li>
                </ul>
                <a href="contact.html#get-quote" class="btn btn-accent rounded-0 px-4 navbar-cta">Get a Design Quote<i class="fas fa-arrow-right ms-3"></i></a>
                <div class="navbar-extra">
                    <p class="section-eyebrow mb-2">Talk To PVDesk</p>
                    <a class="navbar-mobile-contact" href="tel:{PHONE_TEL}">
                        <i class="fas fa-phone-alt"></i><span>{PHONE_DISPLAY}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">
                        <i class="fab fa-whatsapp"></i><span>WhatsApp {WHATSAPP_DISPLAY}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="mailto:{EMAIL}">
                        <i class="fas fa-envelope"></i><span>{EMAIL}</span>
                    </a>
                    <a class="navbar-mobile-contact" href="work-with-us.html">
                        <i class="fas fa-drafting-compass"></i><span>Work With Us</span>
                    </a>
                </div>
            </div>
        </div>
    </nav>
    <!-- Navbar End -->
"""


def footer() -> str:
    return f"""    <!-- Footer Start -->
    <div class="footer mt-5 pt-5">
        <div class="container py-4">
            <div class="row g-5">
                <div class="col-lg-3 col-md-6">
                    <a href="index.html" class="footer-brand" aria-label="PVDesk home">
                        <img src="img/logo-mark.svg" alt="" width="40" height="40">
                        <span>PV<em>Desk</em></span>
                    </a>
                    <p class="mb-3">Solar design, structures and calculators. Practical engineering resources for
                        homeowners, solar engineers, installers, students and EPC teams &mdash; worldwide.</p>
                    <p class="mb-2"><i class="fas fa-phone-alt text-accent me-3"></i><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
                    <p class="mb-2"><i class="fab fa-whatsapp text-accent me-3"></i><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{WHATSAPP_DISPLAY}</a></p>
                    <p class="mb-2"><i class="fas fa-envelope text-accent me-3"></i><a href="mailto:{EMAIL}">{EMAIL}</a></p>
                    <p class="mb-0"><i class="fas fa-globe text-accent me-3"></i>Online, serving a worldwide audience</p>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="mb-4">Free Calculators</h5>
                    <a class="btn btn-link" href="load-calculator.html">Solar Load Calculator</a>
                    <a class="btn btn-link" href="pv-sizing-calculator.html">PV Array Sizing Calculator</a>
                    <a class="btn btn-link" href="battery-calculator.html">Battery Bank Sizing</a>
                    <a class="btn btn-link" href="calculators.html">All Calculators</a>
                    <h5 class="mb-4 mt-4">Company</h5>
                    <a class="btn btn-link" href="about.html">About PVDesk</a>
                    <a class="btn btn-link" href="contact.html">Contact</a>
                    <a class="btn btn-link" href="work-with-us.html">Work With Us</a>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="mb-4">Solar Design Guides</h5>
                    <a class="btn btn-link" href="solar-design-basics.html">How to Design a PV System</a>
                    <a class="btn btn-link" href="solar-tilt-angle-guide.html">Tilt Angle &amp; Azimuth</a>
                    <a class="btn btn-link" href="solar-string-sizing-guide.html">String Sizing</a>
                    <a class="btn btn-link" href="solar-cable-sizing-guide.html">Cable Sizing</a>
                    <a class="btn btn-link" href="battery-bank-sizing-guide.html">Battery Bank Sizing</a>
                    <a class="btn btn-link" href="solar-site-survey-checklist.html">Site Survey Checklist</a>
                </div>
                <div class="col-lg-3 col-md-6">
                    <h5 class="mb-4">Structures &amp; More</h5>
                    <a class="btn btn-link" href="solar-mounting-structures-guide.html">Solar Mounting Structures</a>
                    <a class="btn btn-link" href="wind-load-solar-mounting.html">Wind Load &amp; Uplift</a>
                    <a class="btn btn-link" href="design-guides.html">All Guides</a>
                    <h5 class="mb-4 mt-4">Legal</h5>
                    <a class="btn btn-link" href="privacy-policy.html">Privacy Policy</a>
                    <a class="btn btn-link" href="terms.html">Terms of Use</a>
                    <a class="btn btn-link" href="disclaimer.html">Engineering Disclaimer</a>
                </div>
            </div>
        </div>
        <div class="container">
            <div class="copyright">
                <div class="row">
                    <div class="col-md-6 text-center text-md-start mb-3 mb-md-0">
                        &copy; <span id="footer-year">2026</span> <a href="index.html">PVDesk</a>. All Rights Reserved.
                    </div>
                    <div class="col-md-6 text-center text-md-end">
                        Template by <a href="https://htmlcodex.com" target="_blank" rel="noopener">HTML Codex</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Footer End -->
"""


def floating(active: str) -> str:
    calc_active = ' class="mob-action mob-action-active"' if active == "calculators" else ' class="mob-action"'
    return f"""    <!-- Floating WhatsApp (desktop and tablet) -->
    <a href="https://wa.me/{WHATSAPP}?text=Hello%20PVDesk%2C%20I%20have%20a%20solar%20design%20question." target="_blank" rel="noopener" class="whatsapp-float" aria-label="Chat with PVDesk on WhatsApp">
        <i class="fab fa-whatsapp"></i>
    </a>

    <!-- Back to Top -->
    <a href="#" class="btn btn-lg btn-primary btn-lg-square rounded-circle back-to-top" aria-label="Back to top"><i class="fas fa-arrow-up"></i></a>

    <!-- Mobile Action Bar -->
    <div class="mobile-action-bar">
        <a class="mob-action" href="tel:{PHONE_TEL}"><i class="fas fa-phone-alt"></i><span>Call</span></a>
        <a class="mob-action mob-action-wa" href="https://wa.me/{WHATSAPP}?text=Hello%20PVDesk%2C%20I%20have%20a%20solar%20design%20question." target="_blank" rel="noopener"><i class="fab fa-whatsapp"></i><span>WhatsApp</span></a>
        <a{calc_active} href="calculators.html"><i class="fas fa-calculator"></i><span>Calculators</span></a>
        <a class="mob-action mob-action-accent" href="design-guides.html"><i class="fas fa-book-open"></i><span>Guides</span></a>
    </div>

    <!-- Cookie notice -->
    <div id="cookie-banner" class="cookie-banner" role="region" aria-label="Cookie notice">
        <div class="cookie-inner">
            <p class="mb-0">PVDesk uses essential cookies to work and may use analytics or advertising cookies
                (including Google AdSense) to keep the tools free. See our <a href="privacy-policy.html">Privacy Policy</a>.</p>
            <div class="cookie-actions">
                <button id="cookie-accept" class="btn btn-accent btn-sm rounded-0 px-3 py-2" type="button">Got it</button>
            </div>
        </div>
    </div>
"""


def scripts(extra_scripts: str = "") -> str:
    base = f"""    <!-- JavaScript Libraries -->
    <script src="https://code.jquery.com/jquery-3.4.1.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="lib/wow/wow.min.js"></script>
    <script src="lib/easing/easing.min.js"></script>
    <script src="lib/waypoints/waypoints.min.js"></script>
    <script src="lib/counterup/counterup.min.js"></script>

    <!-- PVDesk scripts -->
    <script src="js/main.js"></script>
    <script src="js/enquiry-form.js"></script>
"""
    if extra_scripts:
        base += extra_scripts.rstrip() + "\n"
    return base


def build_page(page: dict) -> str:
    fragment_path = PAGES_DIR / page["slug"]
    fragment = fragment_path.read_text().rstrip()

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

    active = page.get("active", "none")
    html_out = (
        head(page, extra_head)
        + f"<body>\n"
        + "    <!-- Spinner Start -->\n"
        + '    <div id="spinner" class="show bg-white position-fixed translate-middle w-100 vh-100 top-50 start-50 d-flex align-items-center justify-content-center">\n'
        + '        <div class="spinner-border text-primary" style="width: 3rem; height: 3rem;" role="status">\n'
        + '            <span class="sr-only">Loading...</span>\n'
        + '        </div>\n'
        + '    </div>\n'
        + "    <!-- Spinner End -->\n\n"
        + topbar()
        + "\n"
        + navbar(active)
        + "\n"
        + fragment
        + "\n\n"
        + footer()
        + "\n"
        + floating(active)
        + "\n\n"
        + scripts(extra_scripts)
        + "</body>\n\n</html>\n"
    )
    return html_out


def build_sitemap() -> str:
    today = "2026-12-16"
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for page in PAGES:
        if not page.get("sitemap", True):
            continue
        loc = f"{SITE}/" + ("" if page["slug"] == "index.html" else page["slug"])
        lines += [
            "  <url>",
            f"    <loc>{loc}</loc>",
            f"    <lastmod>{today}</lastmod>",
            f"    <changefreq>{page['changefreq']}</changefreq>",
            f"    <priority>{page['priority']}</priority>",
            "  </url>",
        ]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main() -> None:
    for page in PAGES:
        fragment_path = PAGES_DIR / page["slug"]
        if not fragment_path.exists():
            # 404 and any special pages are handled separately
            print(f"skip (no fragment): {page['slug']}")
            continue
        out = build_page(page)
        (ROOT / page["slug"]).write_text(out)
        print(f"built {page['slug']} ({len(out):,} bytes)")

    (ROOT / "sitemap.xml").write_text(build_sitemap())
    print("built sitemap.xml")


if __name__ == "__main__":
    main()
