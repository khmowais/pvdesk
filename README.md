# PVDesk — pvdesk.website

Source for **[pvdesk.website](https://pvdesk.website)** — a free solar engineering
desk: design guides, mounting-structure explainers, a solar glossary, 50 field
articles and browser-based calculators for homeowners, installers, EPC teams and
students.

The site is plain HTML, CSS and JavaScript with no runtime build dependency beyond
Python's standard library, hosted on GitHub Pages.

## Design system

PVDesk uses a custom **"Solar Field Manual"** identity: blueprint ink, sun yellow
and chalk paper; Bricolage Grotesque for display type, IBM Plex Sans for reading
and IBM Plex Mono for data and annotations. Fonts are self-hosted from `fonts/`
under the SIL Open Font License (licence texts are included beside the files).

See [`DESIGN.md`](DESIGN.md) for the palette, type scale, component rules, motion
principles and critique checklist. `css/style.css` is the single source of truth
for styling; the old template libraries and animation CSS have been removed.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Calculators hub | `calculators.html` |
| Solar Load Calculator | `load-calculator.html` |
| PV Array Sizing Calculator | `pv-sizing-calculator.html` |
| Battery Bank Sizing Calculator | `battery-calculator.html` |
| Design Guides hub | `design-guides.html` |
| Solar Glossary (50 terms) | `solar-glossary.html` |
| Blog hub | `blog.html` |
| Blog articles (50) | `*.html` generated from `tools/blog/*.md` |
| Grid-tied PV design basics | `solar-design-basics.html` |
| Tilt angle & azimuth | `solar-tilt-angle-guide.html` |
| String sizing | `solar-string-sizing-guide.html` |
| Cable sizing | `solar-cable-sizing-guide.html` |
| Mounting structures | `solar-mounting-structures-guide.html` |
| Wind load & uplift | `wind-load-solar-mounting.html` |
| Battery bank sizing | `battery-bank-sizing-guide.html` |
| Site survey checklist | `solar-site-survey-checklist.html` |
| About / Contact / Work With Us | `about.html`, `contact.html`, `work-with-us.html` |
| Legal | `privacy-policy.html`, `terms.html`, `disclaimer.html` |
| Not found | `404.html` |

## Project layout

```
├── index.html … 404.html      generated pages (do not edit directly)
├── css/
│   ├── bootstrap.min.css
│   └── style.css              complete PVDesk design system + components
├── fonts/                     self-hosted WOFF2 typefaces + OFL licences
├── js/
│   ├── main.js                nav, reading progress, blog filter/search, prefill, cookie notice
│   ├── enquiry-form.js        WhatsApp/email message composer
│   ├── calculator.js          Solar Load Calculator engine
│   ├── pv-sizing.js           PV Array Sizing Calculator engine
│   └── battery-sizing.js      Battery Bank Sizing Calculator engine
├── img/                       photos, header schematics (SVG), OG cards, logo, favicon
├── tools/
│   ├── build.py               page + blog builder, metadata, JSON-LD, sitemap, feed, llms.txt
│   ├── blog_lib.py            blog Markdown parser and renderer
│   ├── audit.py               SEO / AEO / accessibility / link audit
│   ├── pages/*.html           page content fragments
│   └── blog/*.md              blog article sources + metadata
├── .nojekyll                  serve built static files without Jekyll
├── feed.xml, llms.txt, sitemap.xml, robots.txt, CNAME, ads.txt
├── DESIGN.md                  design plan and visual system rules
```

## Editing pages

Every HTML page is generated from a fragment in `tools/pages/` wrapped with the
shared `<head>`, top bar, navigation, `<main>`, footer, floating contact controls,
cookie banner and scripts. Page titles, descriptions, keywords, Open Graph images
and sitemap metadata live in the `PAGES` list in `tools/build.py`.

After changing a fragment, CSS, JS or `build.py`, rebuild:

```bash
python3 tools/build.py
```

Fragment markers:

- `<!--HEAD--> … <!--/HEAD-->` — extra `<head>` content (page JSON-LD, meta tags)
- `<!--SCRIPTS--> … <!--/SCRIPTS-->` — page-specific `<script>` tags

The build also regenerates `sitemap.xml`, `feed.xml`, `llms.txt`, the blog index,
the homepage blog teaser, related-reading sections on core guides, and every blog
article.

## Blog posts

Articles live in `tools/blog/*.md`. Each file starts with a `---` front-matter
block containing: `order`, `title`, `description`, `keywords`, `category`, `image`,
`image_alt`, `image_caption`, `read_time` and `quick_answer`. Valid categories are
`Design & Sizing`, `Structures & Mounting`, `Batteries & Storage`,
`Cables & Protection`, `System Planning` and `Maintenance & Troubleshooting`.

The body uses a small, safe Markdown subset: `##`/`###` headings, paragraphs,
lists, pipe tables, bold/italic/code, relative links, and `:::tip`, `:::warning`,
`:::note` or `:::formula` containers closed with `:::`. Raw HTML is escaped, so use
UTF-8 characters for symbols such as ° and ×. Headings become automatic table of
contents entries, and a `## Frequently asked questions` section with `###`
questions also generates `FAQPage` structured data.

Add or edit a file in `tools/blog/`, then run `python3 tools/build.py`. The post is
written to the repository root as `<slug>.html` (the filename without `.md`), added
to `blog.html`, `sitemap.xml`, `feed.xml` and `llms.txt`.

## SEO and AEO

The build generates and keeps in sync:

- **Metadata:** unique titles and descriptions, canonical URLs, robots directives
  allowing large image previews and snippets, Open Graph and Twitter cards with
  1200×630 brand cards from `img/og/` (`width`, `height`, `alt` included), theme
  colour, and RSS discovery.
- **Structured data (JSON-LD):** sitewide `Organization` + `WebSite` graph,
  `BreadcrumbList` on every non-home page, `BlogPosting` + `FAQPage` for articles,
  `WebApplication` for calculators, `CollectionPage`/`ItemList` for hubs,
  `DefinedTermSet` for the glossary, and `AboutPage`/`ContactPage`/`Service` where
  they match visible content. All values are derived from the same data the page
  displays.
- **Answer-first content:** every article and guide has a quick-answer block,
  question-style headings, tables, formula boxes, a real FAQ and an editorial
  standards link; the glossary exposes 50 standalone definitions.
- **Discovery files:** `sitemap.xml` (all indexable pages with lastmod),
  `robots.txt` (explicit search and AI answer crawler access), `feed.xml` (RSS),
  and `llms.txt` (curated Markdown map of core pages, guides, tools and articles).
  `llms.txt` is a low-cost convenience for agents; Google Search does not use it.
- **Internal linking:** navigation and footer hubs, contextual links in every
  article, automatic related-reading bands on core guides, related posts,
  previous/next pager and breadcrumb navigation.
- **Performance:** self-hosted fonts with preload, no animation libraries, no
  jQuery UI/WOW bloat, lightweight header SVGs, lazy-loaded content images with
  dimensions set, and a CSS hero animation plus small vanilla tab/slider logic with
  reduced-motion handling.

Run the audit after every content or template change:

```bash
python3 tools/build.py
python3 tools/audit.py
```

`tools/audit.py` fails on missing/duplicate metadata, invalid JSON-LD, missing
Breadcrumb or page-type schema, broken local links/anchors, duplicate IDs, missing
image alt text, sitemap/feed/llms mismatches, stale template artifacts and other
regressions. It exits 0 only when errors are zero.

After deployment, verify live URLs with Search Console and Bing Webmaster Tools
(submit `https://pvdesk.website/sitemap.xml`) and track a fixed set of real solar
questions across AI assistants to measure citation growth.

## Local preview

```bash
python3 tools/build.py
python3 -m http.server 8000
# open http://localhost:8000/
```

Note: opening pages via `file://` also works for the UI, but for the most faithful
test of root-relative fonts and `<base>` handling use the local HTTP server.

## Calculators

All three calculators run entirely in the browser; no inputs leave the device.

- **Solar Load Calculator** — appliance presets and custom rows, connected load,
  daily/monthly/annual kWh, recommended PV size, optional battery estimate, and a
  shareable summary. Summary is kept in `sessionStorage` (`pvdeskLoadSummary`) so
  the contact/work-with-us forms can be pre-filled during the same session.
- **PV Array Sizing** — daily kWh, peak sun hours, performance ratio and module
  rating → array kWp, module count, area and expected generation.
- **Battery Bank Sizing** — daily energy, autonomy days, DoD and round-trip
  efficiency → nominal kWh, Ah at system voltage, battery count and backup hours.

Each result panel includes a summary the visitor can copy or send via WhatsApp.
The calculators are planning tools: they show their formulas and assumptions and
state clearly that a qualified professional must verify a final design.

## Configuration placeholders

- **Google AdSense** — after approval, add the AdSense loader script in the
  `<head>` of `tools/build.py` (marked with a placeholder comment) and paste the
  exact `ads.txt` line from the AdSense account into `ads.txt`. Never invent a
  publisher ID.
- **Contact details** — phone `+92 317 1084016`, email `hello@pvdesk.website`
  (referenced in `js/calculator.js`, `js/pv-sizing.js`, `js/battery-sizing.js`,
  `js/enquiry-form.js`, page fragments and `build.py`).

## Deployment (GitHub Pages)

1. Repository: [`khmowais/pvdesk`](https://github.com/khmowais/pvdesk), branch `main`.
2. Repository **Settings → Pages**: source **Deploy from a branch**, branch `main`,
   folder `/ (root)`. `.nojekyll` serves the generated files directly.
3. Custom domain: `pvdesk.website` (`CNAME` is included; Enforce HTTPS enabled).
4. DNS at Namecheap:
   - `A @ 185.199.108.153`, `A @ 185.199.109.153`, `A @ 185.199.110.153`,
     `A @ 185.199.111.153`
   - `CNAME www → khmowais.github.io` (currently `work-owais.github.io`, which still
     redirects correctly; update when convenient)
5. Push to `main`; the Pages workflow builds and deploys automatically. Wait for
   the run to finish, then verify the live pages (HTTPS, all sitemap URLs, 404).

## Tests and validation

```bash
python3 tools/build.py           # regenerate all pages and discovery files
python3 tools/audit.py           # metadata, schema, links, anchors, sitemap, feed, llms.txt
for f in js/*.js; do node --check "$f"; done
```

Manual browser checks before release: home hero animation and reduced-motion path,
mobile navigation and action bar, all three calculators, blog filter/search and
deep links, article reading progress, contact/enquiry form, and 360–1440px layouts.

## Credits

Design system and front-end implementation are custom for PVDesk. Base layout
originally adapted from an [HTML Codex](https://htmlcodex.com) template, since
fully restyled. Fonts: Bricolage Grotesque, IBM Plex Sans and IBM Plex Mono under
the SIL Open Font License. Third-party libraries (Bootstrap, Font Awesome, jQuery)
retain their own licences.
