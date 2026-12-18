# PVDesk — Design System ("Solar Field Manual")

This file is the design brief and maintenance guide for the PVDesk visual system.
It follows the process in the `web-design-craft` skill: ground the design in the
subject, commit to a specific direction, build tokens first, then critique in the
browser and remove anything that does not serve the brief.

## Brief

- **Subject:** an independent solar engineering desk — PV sizing, mounting
  structures, solar basics, batteries, cables, protection, field diagnosis and
  practical maintenance and repair services.
- **Audience:** homeowners checking installer quotes, solar engineers and
  designers, installers and technicians, students and EPC teams; English-speaking,
  worldwide.
- **Primary job:** make it easy to trust the numbers and use the free calculators,
  then read the guide or article that answers the next question.
- **Existing anchor:** the blueprint roof-plan hero ("Do the math before the panels
  go up.") with its inline SVG worked example and landing animation. The wider
  system grows out of that artifact.

## Direction

A **solar field manual / drafting studio**, not a SaaS landing page and not a
broadsheet. It pairs deep blueprint ink and chalk paper with sun-yellow marking
tape, technical schematics and editorial typography. The single memorable moment
is the hero: a roof-plan worked example that draws itself in, then hands the
visitor a calculator link with the same numbers.

## Tokens

| Role | Token | Value |
| --- | --- | --- |
| Deep blueprint | `--ink` | `#061A33` |
| Raised navy / links | `--ink-2` | `#0C2A52` |
| Blueprint blue | `--ink-3` | `#17406F` |
| Sun accent | `--accent` | `#F5C400` |
| Accent hover | `--accent-strong` | `#FFD43B` |
| Chalk page | `--bg` | `#F5F4EF` |
| Soft band | `--bg-soft` | `#ECEBE3` |
| Surface | `--surface` | `#FFFFFF` |
| Body text | `--text` | `#0D1E32` |
| Muted text | `--muted` | `#526176` |
| Hairline | `--line` | `#D5D7CE` |
| Strong hairline | `--line-strong` | `#B8BDB0` |
| Success / warning | `--success` / `--danger` | `#1C7A52` / `#B42318` |
| WhatsApp | `--wa` | `#128C4B` |

Accent usage is intentionally narrow: primary CTA, active nav underline, hero
emphasis, eyebrow ticks, formula accents and one full yellow CTA band per home page.

## Typography

| Role | Family | Usage |
| --- | --- | --- |
| Display | Bricolage Grotesque (variable 400–800) | Hero, section headings, cards, numbers in readouts |
| Reading | IBM Plex Sans (variable 400–600) | Body, UI, navigation, buttons |
| Data / annotations | IBM Plex Mono (400/500/600) | Kickers, labels, formulas, tables, metadata, drawing title blocks |

- Fonts are self-hosted in `assets/fonts/` as latin-subset WOFF2 (SIL OFL; licences
  included). Bricolage and Plex Sans are preloaded in `<head>`.
- Hero: `clamp(2.5rem, 4.75vw, 4.3rem)`, weight 700, line-height `.97`, tracking
  `-.04em`. Section H2: `clamp(2rem, 3.4vw, 3rem)`, weight 600, line-height `1.02`,
  tracking `-.035em`.
- Body: 16px base, line-height 1.6–1.75, article measure ~68–74 characters.
- Tables and numeric readouts use `font-variant-numeric: tabular-nums`.
- All-caps micro labels are avoided except where they are genuinely technical:
  drawing title blocks, table headers, document metadata and field labels.

## Layout and rhythm

The homepage runs through nine distinct structures so no two neighbours repeat:

1. **Hero** — asymmetric 7/5 split on a flat blueprint grid. A three-line display
   headline sits beside a live, interactive roof-plan sizer: drag the daily energy
   and peak sun hour controls and the SVG array fills module by module while kWp,
   area, output and assumptions update. The worked example matches the PV sizing
   calculator formula.
2. **Sizing desk** — sticky editorial lead on the left, an accessible tabbed
   workbench on the right (`Load`, `PV array`, `Battery bank`). Each panel has its
   own illustration, formula and direct calculator link; only one panel is shown at
   a time, so there is no repeated card row.
3. **Cobalt statement band** — full-bleed blue poster block with a sun-path line
   drawing and a single row of underlined text links to the four content pillars.
4. **Featured guides** — white section: one large feature guide beside a distinct
   secondary pick and an inline library sentence for the remaining six guides.
5. **Services band** — navy grid band with a short editorial heading, one sentence
   on independent design reviews and maintenance visits, and a single row of
   underlined service links (panel washing, inverter cleaning, MC4 replacement,
   fault diagnosis, annual maintenance, design review). No service cards.
6. **Field notes** — soft paper band with an asymmetric editorial grid: one large
   leading article on the left, two stacked compact notes on the right separated by
   a hairline.
7. **Audience** — bordered split panel: rooftop photograph with an inset hairline
   frame on the left, four audience rows on the right.
8. **CTA band** — full yellow poster section with a sun-path drawing, oversized
   heading, copy below and ink buttons.
9. **FAQ + footer** — quiet two-column accordion, then a navy footer with a yellow
   top rule, brand/contact block and a single multi-column site index (not
   repeated link-card columns).

Interior pages share a compact navy **page header** with a blueprint schematic
(`assets/img/header-*.svg`) anchored right, breadcrumbs in mono, a yellow baseline and a
left-weighted gradient so the artwork never competes with the title. Guide and
blog pages use an 8/4 article + sticky sidebar layout.

Spacing uses a 4/8/16/24/32/48/64/96 rhythm; section padding is
`clamp(4rem, 6.5vw, 6.25rem)`.

### Anti-template rules (enforced)

These rules came from reviewing the site against the "Slop check" heuristics and
current taste-library references:

- No coloured single-side border stripes (top/left accent bars). Emphasis comes
  from full borders, background tone, display type and inset shadow where needed.
- No radial-gradient glow or halo blobs. Backgrounds are flat ink, cobalt, yellow
  or chalk with linear drafting grids.
- No grids of three or more identical cards. Every section uses a different
  structure (tabs, asymmetric notes, split image panel, inline link sentence).
- No tiny tracked eyebrow labels above headings and no numbered step markers.
- Em dashes are removed from the homepage and template copy; use commas, colons
  or full stops instead.
- All text passes 4.5:1 contrast, including footer directory labels and metadata.

## Components

- **Buttons:** `.btn` + `.btn-accent`, `.btn-primary`, `.btn-outline-ink`,
  `.btn-ink`, `.btn-outline-accent`, `.btn-whatsapp`. 2px radius, weight 600, arrow
  icon nudges 3px on hover.
- **Cards and lists:** `.guide-card` (blog/related), `.tool-card` (calculator
  hub/404), `.feature-guide`, `.guide-pick`, `.home-note` inside `.field-notes-grid`
  or `.home-notes`, `.audience-row`. Sections use hairlines and tone shifts; no
  blurred drop shadows or lift animations, and no repeated three-card grid.
- **Interactive pieces:** `.hero-sizer` with two range inputs (`#hero-energy`,
  `#hero-psh`) drives the 16-slot SVG roof plan and five readouts; `.desk` is an
  accessible tablist (`role="tablist"`, arrow/Home/End keys) switching `.desk-panel`
  articles without duplicating card markup.
- **Article:** `.answer-box` (quick answer), `.toc` (two-column list on desktop),
  `.article-body` (hairline section rules, formula blocks, callouts, zebra tables,
  and `.article-figure` diagram figures with natural aspect ratio, hairline frame,
  padding, alt text and optional caption), `.blog-author-box` with
  editorial-standards link, `.blog-pager`, `.blog-sidebar`.
- **Services:** `.services-links` as an underlined inline link row on the home
  services band; service pages reuse the article/answer/FAQ/CTA system with a
  service sidebar, scope, preparation checklist and quote links instead of a
  separate card template.
- **Calculators:** `.calc-panel` with a 3px inset ink top rule, `.calc-table`,
  `.calc-result` tiles (navy / ink-blue / yellow for the primary result), forms
  with 2px radius and yellow focus ring.
- **Glossary:** `.glossary-jump` mono letter buttons, `.glossary-group`,
  two-column `.glossary-grid`, `.glossary-term` with hairline rules and related
  reading link, `.glossary-cta` navy band.
- **Footer & floating controls:** semantic `<footer>`, yellow top rule drawn as a
  pseudo-element, brand/contact block plus one multi-column `.footer-all-links`
  directory (no repeated link-card columns), mobile action bar, WhatsApp float,
  square back-to-top, dismissible cookie notice above the mobile bar.

## Motion

- **Signature:** the hero landing sequence (headline rises, panel fades, sun
  settles, module slots pop in stagger, leaders draw, title block fades), followed
  by a live 16-slot roof plan whose sliders recalculate kWp, module count, area
  and daily output. All motion has a `prefers-reduced-motion` override that renders
  final states immediately.
- No scroll-reveal library, no fade-up on every section, no WOW.js/animate.css.
- Micro-interactions: 180–250ms hover/focus feedback on buttons, rows and links;
  arrow nudges; FAQ plus/minus swap; tab underline slide; image scale on guide
  hover; sizer readouts update live with tabular numerals.
- Reading progress: a 3px yellow bar on article pages, driven by
  `requestAnimationFrame` with `transform: scaleX()`.
- `html { scroll-behavior: smooth }` is disabled for reduced-motion users.

## Content and voice

- Speak plainly to people who check numbers. Use active verbs on buttons ("Open
  the calculators", "Read the design guide", "Work With Us").
- Every claim is sourced from the formulas or stated as a planning estimate.
  No fabricated project counts, testimonials, certifications or universal prices.
- Answer-first blocks on articles, guides and glossary entries; assumptions and
  limits are visible, and corrections are invited through Contact.

## Accessibility and performance floor

- Every page has a skip link, a single `<main id="main-content">`, one `<h1>`,
  semantic landmarks and a logical heading order.
- `:focus-visible` outlines use ink on light surfaces and yellow on dark; all
  interactive elements are keyboard reachable.
- Text contrast targets WCAG 2.2 AA (body ink on chalk, muted text, yellow on ink).
- Images have alt text (empty for decorative), width/height attributes and lazy
  loading below the fold.
- Fonts are self-hosted; legacy animation/icon libraries are reduced to Font
  Awesome + Bootstrap JS + jQuery 3.7.1, all at the end of the body.
- `src/audit.py` enforces metadata, schema, links, anchors, sitemap/feed/llms
  consistency, source-folder integrity and design-system hygiene on every build.

## Files

Editable work is grouped by purpose: `src/` holds Python build tooling,
`content/` holds page fragments, blog Markdown and the reference PDF, and
`assets/` holds everything served under `/assets/...`. Generated pages remain at
the repository root and section folders for GitHub Pages branch-root deployment.

- `assets/css/style.css` — all tokens, layout and components
- `assets/fonts/` — WOFF2 subsets + OFL licence texts
- `assets/img/` — site photos, header schematics (`assets/img/header-*.svg`),
  OG cards (`assets/img/og/*.png`), logo/favicon, and blog covers/diagrams under
  `assets/img/blog/`; the interactive hero schematic is inline SVG in
  `content/pages/index.html`
- `assets/js/main.js` — nav scroll/hide, reading progress, blog filter/search,
  prefill, back-to-top, cookie notice
- `content/pages/index.html`, `content/pages/solar-glossary.html`,
  `content/pages/blog.html`, `content/pages/services.html` and the six service
  fragments in `content/pages/` — primary new layouts
- `src/build.py` — shared head/nav/footer, section-folder URL map, legacy
  redirect stubs, blog renderer, sitemap, feed, llms.txt

## Pre-ship critique checklist

- [ ] First screen communicates "solar engineering desk" without reading body copy.
- [ ] Hero headline fits cleanly at 360, 390, 768, 1200 and 1600px; schematic text
      never clips its frame.
- [ ] Alternating section rhythm preserved; no repeated three-card row.
- [ ] Accent yellow limited to actions, active state, emphasis and the CTA band.
- [ ] All body text ≥ 4.5:1 contrast; focus rings visible on every control.
- [ ] Mobile menu scrolls on short screens; action bar does not cover content;
      cookie notice sits above the bar.
- [ ] Hero animation respects reduced motion; no content hidden when JS fails.
- [ ] Every generated page passes `python3 src/audit.py` with 0 errors/warnings.
- [ ] Nested folder URLs, legacy root redirect stubs and new article figures render
      cleanly at 360–1440px with no horizontal overflow.
- [ ] Live deploy checked over HTTPS (nested pages, redirects, sitemap, feed,
      llms.txt, OG images, 404) and Slop Check remains 0.
