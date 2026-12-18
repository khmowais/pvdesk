# PVDesk — pvdesk.website

Source for **[pvdesk.website](https://pvdesk.website)** — an independent solar
engineering desk: design guides, mounting-structure explainers, solar basics,
maintenance and repair services, a solar glossary, 55 field articles and
browser-based calculators for homeowners, installers, EPC teams and students.

The site is plain HTML, CSS and JavaScript with no runtime build dependency beyond
Python's standard library, hosted on GitHub Pages.

## Design system

PVDesk uses a custom **"Sunfield Manual"** identity: deep pine ink, sunlit ochre,
warm chalk paper and copper accents; Bricolage Grotesque for display type,
IBM Plex Sans for reading and IBM Plex Mono for data and annotations. The logo is
a rounded pine tile with a tilted PV module and amber sun. Fonts are self-hosted
from `assets/fonts/` under the SIL Open Font License (licence texts are included
beside the files).

See [`DESIGN.md`](DESIGN.md) for the palette, type scale, component rules, motion
principles and critique checklist. `assets/css/style.css` is the single source of
truth for styling; the old template libraries and animation CSS have been removed.

## Pages

All indexable content lives in section folders so URLs read like a manual, not a
flat list of files. Legacy flat `*.html` URLs are handled by a compact client-side
router inside `404.html`: no root stub files exist. On GitHub Pages, unknown paths
serve `404.html` (HTTP 404, `noindex`), and the inline head script immediately
forwards known old paths to their new URLs while preserving the query string and
hash.

| Page | Output file / folder |
| --- | --- |
| Home | `index.html` |
| Calculators hub | `calculators/index.html` |
| Solar Load, PV Array Sizing, Battery Bank Sizing calculators | `calculators/<slug>.html` |
| Design Guides hub (8 guides) | `guides/index.html`, `guides/<slug>.html` |
| Solar Glossary (50 terms) | `glossary/index.html` |
| Blog hub | `blogs/index.html` |
| Blog articles (55) | `blogs/<slug>.html` generated from `content/blogs/*.md` |
| Services hub | `services/index.html` |
| Design review and engineering support | `services/solar-design-review.html`, `services/work-with-us.html` |
| Maintenance and repair | `services/solar-panel-cleaning.html`, `services/inverter-cleaning.html`, `services/mc4-connector-replacement.html`, `services/solar-fault-diagnosis.html`, `services/solar-maintenance-plan.html` |
| About | `about/index.html` |
| Contact | `contact/index.html` |
| Legal | `privacy-policy/index.html`, `terms/index.html`, `disclaimer/index.html` |
| Not found | `404.html` |
| Legacy root URLs | client-side redirect map inside `404.html` (no root stub files) |

## Repository layout

The public site is generated into the repository root and section folders because
GitHub Pages publishes the `main` branch from `/ (root)`. The root stays small:
only `index.html`, `404.html` (which also hosts the legacy redirect router),
public section folders, `assets/`, editable sources in `src/` and `content/`, SEO
and deployment files, and docs. Generated HTML should not be edited by hand.

```
├── index.html                generated home page
├── 404.html                  generated not-found page + legacy URL redirect router
├── blogs/                    blog hub + 55 generated articles
├── guides/                   guides hub + 8 generated guides
├── calculators/              calculators hub + 3 generated calculators
├── services/                 services hub + 7 generated service pages
├── glossary/, about/, contact/, privacy-policy/, terms/, disclaimer/
├── assets/
│   ├── css/
│   │   ├── bootstrap.min.css
│   │   └── style.css          complete PVDesk design system + components
│   ├── fonts/                 self-hosted WOFF2 typefaces + OFL licences
│   ├── img/                   photos, SVG schematics, OG cards, blog covers/diagrams, logo, favicon
│   └── js/
│       ├── main.js            nav, reading progress, blog filter/search, prefill, cookie notice
│       ├── enquiry-form.js    WhatsApp/email message composer
│       ├── calculator.js      Solar Load Calculator engine
│       ├── pv-sizing.js       PV Array Sizing Calculator engine
│       └── battery-sizing.js  Battery Bank Sizing Calculator engine
├── content/
│   ├── pages/*.html           page content fragments
│   ├── blogs/*.md             blog article sources + metadata
│   └── reference/pv-desk.pdf  source PDF brief for the PDF-derived articles
├── src/
│   ├── build.py               page/blog builder, URL map, 404 redirect router, metadata, JSON-LD, sitemap, feed, llms.txt
│   ├── blog_lib.py            blog Markdown parser and renderer
│   └── audit.py               SEO / AEO / accessibility / link / redirect-router audit
├── .nojekyll                  serve built static files without Jekyll
├── feed.xml, llms.txt, sitemap.xml, robots.txt, CNAME, ads.txt
├── DESIGN.md                  design plan and visual system rules
└── README.md
```

## Editing pages

Every HTML page is generated from a fragment in `content/pages/` wrapped with the
shared `<head>`, top bar, navigation, `<main>`, footer, floating contact controls,
cookie banner and scripts. Page titles, descriptions, keywords, Open Graph images
and sitemap metadata live in the `PAGES` list in `src/build.py`; `page_out()`
routes each slug into its section folder (`guides/`, `calculators/`, `services/`,
and the directory hubs). Relative `href`/`src` values (including `assets/...`
asset paths) and hard-coded absolute internal URLs in fragments are rewritten to
root-absolute `/assets/...` and section URLs during the build, so sources stay
easy to edit while output URLs remain stable from any nesting depth.

After changing a fragment, CSS, JS or builder code, rebuild:

```bash
python3 src/build.py
```

Fragment markers:

- `<!--HEAD--> … <!--/HEAD-->` — extra `<head>` content (page JSON-LD, meta tags)
- `<!--SCRIPTS--> … <!--/SCRIPTS-->` — page-specific `<script>` tags

The build also regenerates `sitemap.xml`, `feed.xml`, `llms.txt`, the inline
legacy redirect router inside `404.html`, the blog index, the homepage blog
teaser, related-reading sections on core guides, and every blog article. Pages or
posts marked `legacy=False` (in `PAGES`) or `legacy: false` (in blog front matter)
are treated as new URLs and are excluded from the legacy redirect map.

## Blog posts

Articles live in `content/blogs/*.md`. Each file starts with a `---` front-matter
block containing: `order`, `title`, `description`, `keywords`, `category`, `image`,
`image_alt`, `image_caption`, `read_time` and `quick_answer`. Valid categories are
`Design & Sizing`, `Structures & Mounting`, `Batteries & Storage`,
`Cables & Protection`, `System Planning`, `Solar Basics` and
`Maintenance & Troubleshooting` (category labels and order live in
`src/blog_lib.py`).

The body uses a small, safe Markdown subset: `##`/`###` headings, paragraphs,
lists, pipe tables, bold/italic/code, relative links, and `:::tip`, `:::warning`,
`:::note` or `:::formula` containers closed with `:::`. Raw HTML is escaped, so use
UTF-8 characters for symbols such as ° and ×. Headings become automatic table of
contents entries, and a `## Frequently asked questions` section with `###`
questions also generates `FAQPage` structured data.

Diagrams and illustrations use a figure block on its own line:

```markdown
![Alt text describing the diagram](assets/img/blog/pdf/example.png "Caption shown below the image")
```

`src/blog_lib.py` validates the PNG dimensions and emits responsive lazy
`<figure class="article-figure">` markup with intrinsic `width`/`height`, alt text
and an optional caption. Source PDF diagrams are re-themed brand illustrations in
`assets/img/blog/pdf/`.

Add or edit a file in `content/blogs/`, then run `python3 src/build.py`. The post is
written to `blogs/<slug>.html` (the filename without `.md`), added to
`blogs/index.html`, `sitemap.xml`, `feed.xml` and `llms.txt`.

## SEO and AEO

The build generates and keeps in sync:

- **Metadata:** unique titles and descriptions, canonical URLs, robots directives
  allowing large image previews and snippets, Open Graph and Twitter cards with
  1200×630 brand cards from `assets/img/og/` (`width`, `height`, `alt` included), theme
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
- **Internal linking:** section-folder routing, navigation dropdowns for
  calculators, guides and services, a footer site index, contextual links in every
  article, automatic related-reading bands on core guides, related posts,
  previous/next pager and breadcrumb navigation.
- **Performance:** self-hosted fonts with preload, no animation libraries, no
  jQuery UI/WOW bloat, lightweight header SVGs, lazy-loaded content images with
  dimensions set, and a CSS hero animation plus small vanilla tab/slider logic with
  reduced-motion handling.

Run the audit after every content or template change:

```bash
python3 src/build.py
python3 src/audit.py
```

`src/audit.py` fails on missing/unexpected generated HTML, a stale 404 legacy
redirect router, missing/duplicate metadata, invalid JSON-LD, missing
Breadcrumb or page-type schema, broken local links/anchors, duplicate IDs, missing
image alt text, sitemap/feed/llms mismatches, stale template artifacts and other
regressions. It exits 0 only when errors and warnings are zero.

After deployment, verify live URLs with Search Console and Bing Webmaster Tools
(submit `https://pvdesk.website/sitemap.xml`) and track a fixed set of real solar
questions across AI assistants to measure citation growth.

## Local preview

```bash
python3 src/build.py
python3 -m http.server 8000
# open http://localhost:8000/
```

Open section URLs directly, for example `http://localhost:8000/blogs/`,
`http://localhost:8000/guides/solar-design-basics.html` or
`http://localhost:8000/services/`. Python's built-in server returns its own
generic 404 instead of `404.html`, so the legacy redirect router is exercised on
GitHub Pages (or any static host configured to serve `404.html`). Opening pages via
`file://` does not resolve root-absolute links (`/assets/css/...`, `/assets/img/...`),
so use the local HTTP server for testing.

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

## Services and maintenance

`services/index.html` explains the two kinds of help PVDesk coordinates:

- **Design and engineering support** — independent design reviews and second
  opinions on installer quotes (`solar-design-review.html`), plus broader
  engineering support (`work-with-us.html`).
- **Maintenance and repair** — solar panel washing and cleaning
  (`solar-panel-cleaning.html`), inverter cleaning and cooling
  (`inverter-cleaning.html`), MC4 connector and DC cable repair
  (`mc4-connector-replacement.html`), fault diagnosis (`solar-fault-diagnosis.html`)
  and an annual maintenance plan (`solar-maintenance-plan.html`).

Service pages provide scope, safety caveats, what information to send and an FAQ
with `Service` and `FAQPage` structured data. They never quote fixed prices or
invent credentials; every booking starts with photos, system details and a
written scope from `contact/index.html` or WhatsApp.

## Configuration placeholders

- **Google AdSense** — after approval, add the AdSense loader script in the
  `<head>` of `src/build.py` (marked with a placeholder comment) and paste the
  exact `ads.txt` line from the AdSense account into `ads.txt`. Never invent a
  publisher ID.
- **PVDesk contact details** — phone / WhatsApp `+92 317 1084016`, email `hello@pvdesk.website`.
- **Site developer** — Owais Khawaja, LinkedIn `https://www.linkedin.com/in/the-mohammad-owais/`, WhatsApp `+92 348 5768439` (for anyone wanting a similar website built).
  (referenced in `assets/js/calculator.js`, `assets/js/pv-sizing.js`, `assets/js/battery-sizing.js`,
  `assets/js/enquiry-form.js`, page fragments and `src/build.py`).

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
python3 src/build.py            # regenerate all pages and discovery files
python3 src/audit.py            # metadata, schema, links, anchors, sitemap, feed, llms.txt
for f in assets/js/*.js; do node --check "$f"; done
```

Manual browser checks before release: home hero animation and reduced-motion path,
hero sizer and sizing-desk tabs, mobile navigation and action bar, all three
calculators, blog filter/search and deep links, nested article/guide/service
pages, article figures, the 404 legacy redirect router, reading progress, contact/enquiry form,
and 360–1440px layouts.

## Credits

Designed and built by [Owais Khawaja](https://www.linkedin.com/in/the-mohammad-owais/) for PVDesk. Fonts: Bricolage Grotesque,
IBM Plex Sans and IBM Plex Mono under the SIL Open Font License. Third-party
libraries (Bootstrap, Font Awesome, jQuery) retain their own licences.
