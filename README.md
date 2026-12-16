# PVDesk — pvdesk.website

Source for **[pvdesk.website](https://pvdesk.website)** — a free solar engineering
resource: design guides, mounting-structure explainers and browser-based calculators
for homeowners, installers, EPC teams and students.

The site is plain HTML, CSS and JavaScript with no runtime dependencies, hosted on
GitHub Pages.

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Calculators hub | `calculators.html` |
| Solar Load Calculator | `load-calculator.html` |
| PV Array Sizing Calculator | `pv-sizing-calculator.html` |
| Battery Bank Sizing Calculator | `battery-calculator.html` |
| Design Guides hub | `design-guides.html` |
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
├── index.html … 404.html     generated pages (do not edit directly)
├── css/
│   ├── bootstrap.min.css
│   └── style.css              design system + PVDesk components
├── js/
│   ├── main.js                menus, counters, cookie notice, prefill
│   ├── enquiry-form.js        WhatsApp/email message composer
│   ├── calculator.js          Solar Load Calculator engine
│   ├── pv-sizing.js           PV Array Sizing Calculator engine
│   └── battery-sizing.js      Battery Bank Sizing Calculator engine
├── img/                       photos, logo SVGs, generated icons, favicon
├── lib/                       WOW.js, Waypoints, CounterUp, easing
├── tools/
│   ├── build.py               page + blog builder
│   ├── blog_lib.py            blog Markdown parser and renderer
│   ├── pages/*.html           page content fragments
│   └── blog/*.md              blog article sources + metadata
├── .nojekyll                  serve the built static files without Jekyll
├── robots.txt, sitemap.xml, CNAME, ads.txt
```

## Editing pages

Every HTML page is generated from a fragment in `tools/pages/` wrapped with the
shared `<head>`, top bar, navigation, footer, floating contact controls, cookie
banner and scripts. Page titles, descriptions, keywords and sitemap metadata live
in the `PAGES` list in `tools/build.py`.

After changing a fragment or `build.py`, rebuild:

```bash
python3 tools/build.py
```

Fragment markers:

- `<!--HEAD--> … <!--/HEAD-->` — extra `<head>` content (JSON-LD, page-specific tags)
- `<!--SCRIPTS--> … <!--/SCRIPTS-->` — page-specific `<script>` tags

The build also regenerates `sitemap.xml` and every blog article, and fills the blog
index and homepage teaser with the current posts.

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
questions also generates FAQ structured data.

Add or edit a file in `tools/blog/`, then run `python3 tools/build.py`. The post is
written to the repository root as `<slug>.html` (the filename without `.md`), added
to `blog.html` and included in `sitemap.xml`.

## Local preview

```bash
python3 tools/build.py
python3 -m http.server 8000
# open http://localhost:8000/
```

Note: opening pages via `file://` also works for the UI, but for the most faithful
test of `<base>`-less relative URLs use the local HTTP server.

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

1. Push the repository to GitHub (`khmowais/pvdesk`).
2. Repository **Settings → Pages**: source **Deploy from a branch**, branch `main`,
   folder `/ (root)`. The `.nojekyll` file serves the generated files directly.
3. Custom domain: `pvdesk.website` (the `CNAME` file is already included).
4. DNS at the registrar (Namecheap):
   - `A @ 185.199.108.153`, `A @ 185.199.109.153`, `A @ 185.199.110.153`,
     `A @ 185.199.111.153`
   - `CNAME www → khmowais.github.io`
   - Remove the default parking `CNAME` and URL-redirect records first.
5. Enable **Enforce HTTPS** after the certificate is issued.

## Tests / validation

This is a static site; there is no test framework. Recommended checks after edits:

```bash
python3 tools/build.py
for f in js/*.js; do node --check "$f"; done
python3 - <<'EOF'
# verify no local href/src is missing and no leftover brand references
import glob, os, re
for f in glob.glob("*.html"):
    h = open(f, encoding="utf-8").read()
    for m in re.finditer(r'(?:href|src)="([^"]+)"', h):
        u = m.group(1)
        if u.startswith(("http", "mailto:", "tel:", "#", "data:", "javascript:")):
            continue
        p = u.split("#")[0].split("?")[0]
        if p and not os.path.exists(p):
            print("MISSING", f, u)
EOF
```

Also test the three calculators and the contact/work-with-us forms in a browser
before deploying.

## Credits

Design system based on the [HTML Codex](https://htmlcodex.com) solar template,
adapted and extended for PVDesk. Third-party libraries retain their own licences.
