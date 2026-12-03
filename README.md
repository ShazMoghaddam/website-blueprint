<p align="center">
  <a href="https://shazmoghaddam.github.io/website-blueprint/">
    <img src="assets/banner.png" alt="Website Blueprint: modern websites for any business, big or small. 11 chapters, 20 charts, 9 diagrams and 3 example businesses, with phone screens in calm, vibrant and experimental styles." width="100%">
  </a>
</p>

# Website Blueprint

[![Check](https://github.com/ShazMoghaddam/website-blueprint/actions/workflows/ci.yml/badge.svg)](https://github.com/ShazMoghaddam/website-blueprint/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Read online](https://img.shields.io/badge/read-online-B8400B)](https://shazmoghaddam.github.io/website-blueprint/)
[![Release](https://img.shields.io/github/v/release/ShazMoghaddam/website-blueprint?color=5B5DE0)](https://github.com/ShazMoghaddam/website-blueprint/releases)

A living blueprint for building modern websites for any business, big or small: what visitors see and use, what the owner manages behind the scenes, how the work is sold and delivered, and how it's looked after once it's live.

> I don't just build you a website. I build something your team finds easy to run and your customers find easy to use.

**[Read it online →](https://shazmoghaddam.github.io/website-blueprint/)** 11 chapters, light and dark, with search.

**Contents:** [The chapters](#the-chapters) · [Three example businesses](#three-example-businesses) · [Research and data](#research-and-data) · [How it's built](#how-its-built) · [Run it](#run-it) · [Layout](#layout) · [Writing rules](#writing-rules)

## The chapters

| # | Chapter | What it covers | Status |
|---|---|---|---|
| 01 | [The common base](content/01-the-common-base.md) | The shared foundation: customer site, owner dashboard, back end, database and connected services | ✅ Ready |
| 02 | [Modules by business type](content/02-modules.md) | Shop, bookings, memberships, listings, enquiries and events, and which businesses need which | ✅ Ready |
| 03 | [Design and user experience](content/03-design-and-ux.md) | Navigation, phone and thumb first, accessibility, the 2026 look and speed, with example home screens | ✅ Ready |
| 04 | [The owner dashboard](content/04-owner-dashboard.md) | Content, prices, stock, orders, timetables, customers and roles, a checkout that keeps buyers, and dashboards designed for a phone | ✅ Ready |
| 05 | [Modern features for 2026](content/05-modern-features.md) | One-tap payments, three-tap booking, passkeys, being found, AI where it helps, what it takes to run a site, and sites to learn from | ✅ Ready |
| 06 | [Platform or custom build](content/06-platform-or-custom.md) | When Shopify, Squarespace or a booking tool wins, and when custom does | ✅ Ready |
| 07 | [UK essentials](content/07-uk-essentials.md) | Privacy, cookies, accessibility, consumer rules and payments. Not legal advice | ✅ Ready |
| 08 | [From first call to launch](content/08-client-journey.md) | Discovery, design, build, sign-off, launch, handover and training | ✅ Ready |
| 09 | [Care and maintenance](content/09-care-and-maintenance.md) | Updates, backups, monitoring, support and change requests | ✅ Ready |
| 10 | [How to talk about it](content/10-pitch.md) | The outcome-first pitch, with lines for each type of business | ✅ Ready |
| 11 | [Plain-English glossary](content/11-glossary.md) | Developer and client terms, each with what it actually means | ✅ Ready |

Made with my own open-source tools: charts by [Bezel Charts](https://github.com/ShazMoghaddam/bezel-charts), live tiles by [Bezel](https://github.com/ShazMoghaddam/bezel), dot animations by [Orbs](https://github.com/ShazMoghaddam/orbs) and digits by [KNOK](https://github.com/ShazMoghaddam/knok-matrix).

## Three example businesses

Three fictional businesses run through every chapter, so each idea is shown working. Any resemblance to a real business is a mistake.

- **Wagtail & Co (dog care):** books walks, day care and grooming, and sells food, treats and grooming products.
- **Still Room Yoga:** books classes, sells class packs and memberships, and sells mats, bottles and bands.
- **Fernbrook Primary School:** shares news and term dates, keeps its required information up to date, handles admissions enquiries and takes payments for trips and clubs.

## Research and data

Trends and figures are researched on the web, never written from memory.

- **[research/sources.md](research/sources.md):** what I found, in my own words, with a link and a date for every source and a note on scope (UK, US or global). It also lists what's still to research.
- **[data/](data/README.md):** the figures behind the charts, one CSV per chart. Every row has a source, a link, a published date and the date I last checked it, plus an `estimate` column so my own estimates can never pass as sourced facts. `tests/test_data.py` enforces all of this.

## How it's built

- **Chapters are Markdown** in `content/`. The number at the front of each file name sets the order; the rest becomes the page address (`03-design-and-ux.md` is published at `/design-and-ux/`).
- **One build script** (`python -m blueprint.build`) turns them into a static, multi-page site in `docs/`, which GitHub Pages serves. It adds the chapter menu, previous and next links, a search index, a sitemap and a 404 page. The same input always gives the same output.
- **Links between chapters are checked.** Write them as links to the file, such as `[hybrids](02-modules.md#hybrids)`. The build turns them into page addresses and stops with a clear message if the chapter or heading doesn't exist.
- **Every finished chapter has the same shape:** an *In short* box at the top, then the sections, then *For the three examples*, *Questions to ask the client* and *Sources*. The build won't publish a chapter marked `ready` without them.
- **Diagrams and charts are placed with one line.** `{% diagram system-map %}` puts `diagrams/system-map.svg` into the page, so it follows light and dark mode. `{% chart modules-matrix %}` puts in a chart drawn with [Bezel Charts](https://github.com/ShazMoghaddam/bezel-charts), in both themes, with its caption, source and a *Show the data* table. The build stops if a name doesn't exist.
- **Charts come from the data.** `python -m blueprint.charts` reads `data/` and draws every chart into `charts/` with Bezel Charts (pinned to an exact version), plus a data snapshot for each. On Dependabot's Bezel Charts pull requests, the shared [Redraw charts](.github/workflows/redraw-charts.yml) workflow redraws them for you.
- **Mockups can include charts.** `{{chart:name}}` inside a mockup places a Bezel Charts chart drawn by `blueprint/charts.py` (its `MOCK_CHARTS`), in both themes. Their figures are made-up examples, so they live in the code, not in `data/`.
- **Phone mockups are real HTML.** `{% mockups still-room-yoga fernbrook-primary %}` places phones side by side from `mockups/`, each in its own design personality (calm, vibrant or experimental) with light and dark colours. Live Bezel tiles and Orbs animations run inside them. Their scripts are served from this repo and loaded only on pages that use them, and Orbs stops moving for anyone whose device asks for less motion.
- **Fast and private by design.** No trackers, no cookies, no font CDN: the fonts (Inter, JetBrains Mono and Playfair Display italic, all SIL Open Font Licence) are served from this repo. The only scripts are the search box and, on pages with mockups, the Bezel tiles and Orbs. All of them run entirely in your browser.
- **A bit of punch.** Every chapter has its own colour, shown on its number, its *In short* box, its headings and its card. Chapter numbers are drawn in my [KNOK](https://github.com/ShazMoghaddam/knok-matrix) digits (`blueprint/knok.py`), and each title ends in an italic display serif. The footer carries my two-tone signature, in this site's own colours.
- **Checks on every pull request** ([Check](.github/workflows/ci.yml)): lint, British spelling, no em dashes, chapter details, every internal link and heading, accessibility basics (page language, one main heading per page, alt text, no repeated ids), and that `docs/` matches a fresh build.

### What the chapter header does

Each chapter starts with a short header. `title`, `summary` and `status` are always required.

```yaml
---
title: Design and user experience
summary: One sentence, shown on the home page, under the title and in search results.
status: draft   # draft or ready
in_short:       # needed once the chapter is ready
  - The first key point.
  - The second key point.
---
```

- `status: draft` shows a "Being written" badge on the home page, a hollow dot in the menu and a note at the top of the chapter.
- `status: ready` needs an `in_short:` list in the header (shown as the *In short* box, with Markdown links allowed) and the three closing sections. A reference page (`kind: reference`, such as the glossary) only needs `## Sources` at the end.
- Put a value in double quotes if it contains a colon, or the build stops and says so.
- Use `##` and `###` for headings. The title is the page's only main heading, so a `#` in the text stops the build. `##` headings also appear under the chapter's name in the menu.

## Run it

```bash
pip install -e ".[dev]"
python -m blueprint.charts       # draws the charts from data/ into charts/
python -m blueprint.build        # writes the site to docs/
python -m http.server -d docs    # open http://localhost:8000
pytest                           # the same checks CI runs
python assets/build.py           # redraws the banner and social preview (needs rsvg-convert, Inter and Playfair Display)
```

Commit the updated `charts/` and `docs/` along with any change to `content/`, `data/`, `diagrams/` or `blueprint/`. CI fails if they don't match.

## Layout

```text
content/              the chapters, in Markdown (index.md is the home page)
blueprint/build.py    turns content/ into the site
blueprint/charts.py   draws the charts from data/ with Bezel Charts
blueprint/branding.py draws the README banner and the social preview
assets/               the banner and social preview (python assets/build.py)
diagrams/             hand-drawn SVG diagrams
mockups/              phone mockups of the example sites, in HTML, with their photos
charts/               the drawn charts, their data snapshots and captions (don't edit by hand)
blueprint/templates/  the page template
blueprint/assets/     CSS, the search script and the fonts
docs/                 the built site, served by GitHub Pages (don't edit by hand)
research/             research notes with dated sources
data/                 chart figures, each row with its source and date
tests/                writing rules, data sources, chapter details, links and accessibility
```

## Writing rules

Plain English, British spelling and no em dashes. Every figure links to its source with a date, and anything that's my own estimate is labelled as one. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full list.

## Licence

[MIT](LICENSE), except the photographs in `mockups/photos/`, which are © Shaz Moghaddam, all rights reserved, and aren't covered by the MIT licence. Please don't reuse them.

---

Created by **Shaz Moghaddam** · London  
[Website](https://shazmoghaddam.github.io/) · [LinkedIn](https://www.linkedin.com/in/shazmoghaddam/)
