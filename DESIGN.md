# PVDesk — Design System ("Solar Field Manual")

This file is the design brief and maintenance guide for the PVDesk visual system.
It follows the process in the `web-design-craft` skill: ground the design in the
subject, commit to a specific direction, build tokens first, then critique in the
browser and remove anything that does not serve the brief.

## Brief

- **Subject:** an independent solar engineering desk — PV sizing, mounting
  structures, batteries, cables, protection and field diagnosis.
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

- Fonts are self-hosted in `fonts/` as latin-subset WOFF2 (SIL OFL; licences
  included). Bricolage and Plex Sans are preloaded in `<head>`.
- Hero: `clamp(2.5rem, 4.75vw, 4.3rem)`, weight 700, line-height `.97`, tracking
  `-.04em`. Section H2: `clamp(2rem, 3.4vw, 3rem)`, weight 600, line-height `1.02`,
  tracking `-.035em`.
- Body: 16px base, line-height 1.6–1.75, article measure ~68–74 characters.
- Tables and numeric readouts use `font-variant-numeric: tabular-nums`.
- All-caps micro labels are avoided except where they are genuinely technical:
  drawing title blocks, table headers, document metadata and field labels.

## Layout and rhythm

Home page runs through five distinct structures so no two neighbours repeat:

1. **Hero** — asymmetric 7/5 split, dark blueprint grid, bespoke roof-plan SVG
   that draws itself module by module.
2. **Tools index** — sticky editorial lead on the left, three numbered step rows
   on the right with formula chips. A sequence, so numbers are information.
3. **Capabilities band** — full-width navy panel with a 4-cell hairline grid.
4. **Featured guides** — white section: one large feature guide plus a five-row
   compact thumbnail list.
5. **Blog field notes** — soft paper band with three text-only article teasers
   separated by hairlines (no repeated image-card grid).
6. **Audience** — bordered split panel, photo left, four link rows right.
7. **CTA band** — full yellow section with a technical sun-path line drawing and
   ink buttons.
8. **FAQ** — two columns: quiet intro left, hairline accordion right with custom
   plus/minus controls.
9. **Footer** — navy, yellow top rule, brand statement, contact list and four link
   columns.

Interior pages share a compact navy **page header** with a blueprint schematic
(`img/header-*.svg`) anchored right, breadcrumbs in mono, a yellow baseline and a
left-weighted gradient so the artwork never competes with the title. Guide and
blog pages use an 8/4 article + sticky sidebar layout.

Spacing uses a 4/8/16/24/32/48/64/96 rhythm; section padding is
`clamp(4rem, 6.5vw, 6.25rem)`.

## Components

- **Buttons:** `.btn` + `.btn-accent`, `.btn-primary`, `.btn-outline-ink`,
  `.btn-ink`, `.btn-outline-accent`, `.btn-whatsapp`. 2px radius, weight 600, arrow
  icon nudges 3px on hover.
- **Cards:** `.guide-card` (blog/related), `.tool-card` (calculator hub/404),
  `.feature-guide`, `.guide-list-row`, `.home-note`, `.home-notes`,
  `.audience-row`, `.capability`. Cards use hairlines and tone shifts; no blurred
  drop shadows or lift animations.
- **Article:** `.answer-box` (quick answer), `.toc` (two-column list on desktop),
  `.article-body` (hairline section rules, formula blocks, callouts, zebra tables),
  `.blog-author-box` with editorial-standards link, `.blog-pager`, `.blog-sidebar`.
- **Calculators:** `.calc-panel` with 3px ink top rule, `.calc-table`,
  `.calc-result` tiles (navy / ink-blue / yellow for the primary result), forms
  with 2px radius and yellow focus ring.
- **Glossary:** `.glossary-jump` mono letter buttons, `.glossary-group`,
  two-column `.glossary-grid`, `.glossary-term` with hairline rules and related
  reading link, `.glossary-cta` navy band.
- **Footer & floating controls:** semantic `<footer>`, yellow top border, mobile
  action bar, WhatsApp float, square back-to-top, dismissible cookie notice above
  the mobile bar.

## Motion

- **Signature:** the hero landing sequence (text rises, schematic frame fades,
  roof scales in, sun settles, 11 modules pop in stagger, leaders draw, title block
  fades). All of it is CSS and has a `prefers-reduced-motion` override that renders
  final states immediately.
- No scroll-reveal library, no fade-up on every section, no WOW.js/animate.css.
- Micro-interactions: 180–250ms hover/focus feedback on buttons, rows and links;
  arrow nudges; FAQ plus/minus swap; image scale on guide card hover.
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
- `tools/audit.py` enforces metadata, schema, links, anchors, sitemap/feed/llms
  consistency and design-system hygiene on every build.

## Files

- `css/style.css` — all tokens, layout and components
- `fonts/` — WOFF2 subsets + OFL licence texts
- `img/hero` inline in `tools/pages/index.html`; `img/header-*.svg`; `img/og/*.png`
- `js/main.js` — nav scroll/hide, reading progress, blog filter/search, prefill,
  back-to-top, cookie notice
- `tools/pages/index.html`, `tools/pages/solar-glossary.html`, `tools/pages/blog.html`
  — primary new layouts
- `tools/build.py` — shared head/nav/footer, blog renderer, sitemap, feed, llms.txt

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
- [ ] Every generated page passes `python3 tools/audit.py` with 0 errors/warnings.
- [ ] Live deploy checked over HTTPS (pages, sitemap, feed, llms.txt, 404).
