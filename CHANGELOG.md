# Changelog

All notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

### Charts
- Bezel Charts 1.15.0, up from 1.14.0, with the Redraw charts workflow pinned to match. Every chart is redrawn.
- Chapter 06's platform chart is a treemap again: tiles sized by share and coloured by kind. 1.15.0 shows each tile's value once, where 1.14.0 repeated it as a share.
- Chapter 09's WordPress chart is drawn from the real counts again. 1.15.0 writes the whole axis as 0, 5k, 10k, 15k, so the workaround of drawing it in thousands is gone.

### Chapter 05
- New section, *Where I find ideas*: Hallmark, Unslop, Astryx, 21st and Hairline, with one line on what each is good for and how to borrow ideas responsibly (licences, credit, rebuilding in the site's own style, no heavy libraries for one effect). Research notes section 16.

### Design
- The README banner and social preview now match the site: "Blueprint" in the italic display serif, and the two-tone stripe in the footer's violet and tangerine.
- More colour and punch: every chapter has its own colour, shown on its number, its *In short* box, its section headings, its menu entry and its card on the home page. A strip of all eleven colours runs under the home page header.
- A mismatched type pairing: each title now ends in Playfair Display italic, against Inter for everything else. The font is served from the repo, like the others.
- Chapter numbers drawn in my KNOK digits, on chapter pages and the home page cards (`blueprint/knok.py`).
- The home page header gains colour glows and the three example phones from the banner.
- The footer keeps the two-tone diagonal but in its own colours (electric violet and tangerine in light mode, lime and hot pink in dark), with a tidier layout: three columns over one quiet row along the bottom, and no arrows around the copyright line.

## [1.0.0] - 2026-12-03

The first complete release: all 11 chapters are ready, with 20 charts, 9 diagrams, six phone mockups and three example businesses running through every chapter.

### Launch
- A README banner and a GitHub social preview, drawn in code (`blueprint/branding.py`, rendered by `python assets/build.py`): blueprint-paper navy, three phones in the calm, vibrant and experimental styles, and my two-tone signature along the bottom.
- Shared links now show the social preview (Open Graph and large-card tags on every page).
- README: the banner, a release badge and one consistent *Ready* status for every chapter.
- Version 1.0.0 in `pyproject.toml`.

### Chapters 08 to 11: every chapter is now ready
- **08 From first call to launch:** the six steps (first call, discovery, design, build, testing and launch), handover and training, and who does what. A client journey diagram, a chart of who looks after UK business websites (stacked columns) and a project timeline (waterfall, my estimate).
- **09 Care and maintenance:** what a care plan includes, updates and security, backups and recovery, monitoring, fixes versus change requests, check-ins and keeping the site current (including when AI is worth adding). A care calendar diagram and a chart of WordPress vulnerabilities per year (area).
- **10 How to talk about it:** the core pitch, outcomes instead of features, pitch lines for all eight business types, answers to common questions and words to avoid. A chart of UK businesses with a website (grouped bars).
- **11 Plain-English glossary:** client, project and developer terms, each in one or two plain sentences, linked to the chapters that cover them.
- New data: `project-timeline.csv` (my estimate) and `wordpress-vulnerabilities.csv`. New research notes, section 15.

### Site
- The two-tone footer from my own site: purple and teal in light mode, amber and pink in dark mode, split on the diagonal, with the signature, links and licence line.
- Glossary terms use definition lists, styled to match the chapters.

### Build
- `kind: reference` in a page's header marks a reference page, such as the glossary. It needs the *In short* box and must end with `## Sources`, but skips the examples and client questions. Unknown kinds stop the build.

### Chapter 07: UK essentials
- Written: business details on the site, privacy and the ICO fee, cookies after the 2025 Act, marketing emails and the soft opt-in, accessibility (including schools and the public sector rules), prices, cancellation rights and reviews, taking payments safely, and a checklist before launch.
- A launch checklist diagram: six groups of checks, plus what schools need on top.
- Two charts from the UK Cyber Security Breaches Survey 2025/2026: businesses hit by a breach or attack, by size (a colour per size), and basic security controls (horizontal bars, coloured by whether the site or the business covers them).
- New research notes on trading disclosures, the ICO fee, marketing emails, cancellation rights, schools, school payments, card payments and cyber breaches.

### Chapter 06: Platform or custom build
- Written: the five routes, what platforms do well, where they get in the way (app stacks, speed, design limits, leaving), what a custom build gives and asks of the owner, the middle ground of a custom front with a platform behind, and how I decide.
- A decision flowchart: four questions, asked in order, leading to one of five routes.
- Three charts: sites by platform (horizontal bars coloured by kind), Shopify stores by number of apps (a colour per band) and how the five routes compare (matrix, my estimate).
- New research notes on Shopify app stacks, Mindbody, Momence, Time To Pet, Squarespace scheduling, leaving Squarespace and headless Shopify.

### Chapter 04: The owner dashboard
- Written: the three jobs of a dashboard, updating content and prices safely, sales, stock and orders, timetables and bookings, customers and messages, roles and permissions, guard rails, and designing it phone first.
- Two charts from Baymard Institute: baskets never bought (gauge) and why ready buyers give up (bars, coloured by what a better checkout fixes).
- A checkout flow diagram, in the same style as the booking flow.
- Three owner dashboard mockups (Wagtail & Co, Still Room Yoga, Fernbrook Primary School) on one shared design system, with Bezel Charts sparklines and a progress bar inside.

### Build
- `{{chart:name}}` places a Bezel Charts chart inside a mockup, in both themes.

### Chapter 05: Modern features for 2026
- Written: paying in one tap, booking in three taps, passkeys, being found in search and AI answers, adding AI when it helps (always with a route to a person), phone-friendly dashboards, what it takes to keep a site running, sites to learn from (Mantis, Locomotive and my own site) and a hype-or-worth-it table.
- Four charts, each a different type: how the UK pays online (stacked bars), clicks with and without an AI summary (grouped bars), how people find local businesses (lines) and sign-ins with a passkey (rings).
- A booking flow diagram: three taps, and what the back end does at each step.
- New research notes on Google Business Profile, Google's AI search guide, customers' expectations of AI, passkeys and the studios.

### Mockups refresh
- The three example home screens now show three design personalities: calm (Fernbrook Primary School: warm neutrals with one tangerine pop), vibrant (Larchmere Homes: electric violet, lime and coral) and experimental (Still Room Yoga: a dusk gradient, oversized italic type and a breathing animation).
- Larchmere Homes uses real photos of a London home in place of the drawing, with all metadata removed, plus a "24 new homes" count in KNOK digits.
- Still Room Yoga gets a live Orbs animation and the softer Bezel *relief* clock face.
- The Orbs script (1.8.0) is served from the site and loaded only on pages that use it.
- New test: photos carry no metadata. The photos are © Shaz Moghaddam and not covered by the MIT licence.

### Chapter 03: Design and user experience
- Written: navigation in the customer's words, phone and thumb first, accessibility to WCAG 2.2 AA, the 2026 look, and speed.
- Four charts from the research, each a different type: UK traffic by device (donut), accessibility failures 2019 to 2026 (line), the six most common failures (bars) and Core Web Vitals on phones and computers (grouped bars).
- A diagram of where a thumb reaches on a phone.
- Phone mockups of three example home screens, in light and dark: Still Room Yoga, Fernbrook Primary School and Larchmere Homes, a fictional estate agent used here to show listings. A live Bezel clock and calendar run inside them.
- New research notes: how people hold phones, hidden navigation, tap target size and the Core Web Vitals thresholds.

### Build
- `{% mockups … %}` places phone mockups side by side. The Bezel tiles script (2.3.0) is served from the site and loaded only on pages that use a tile.
- The writing checks now cover the mockups, and skip the vendored script.

### Chapters
- **01 The common base** and **02 Modules by business type** are written: the base every site shares, who looks after what, the services it plugs into, the six modules (shop, bookings, memberships, listings, enquiries, events), how they combine for hybrids, and how to choose them.
- The three fictional example businesses now have names: Wagtail & Co (dog care), Still Room Yoga and Fernbrook Primary School.
- Every finished chapter has the same shape: an *In short* box, then the sections, then *For the three examples*, *Questions to ask the client* and *Sources*. The build enforces it.

### Visuals
- Two hand-drawn diagrams that follow light and dark mode: how a business website fits together, and front end and back end side by side.
- The first chart, drawn with Bezel Charts' matrix: which modules each of eight business types needs (my estimate), with a *Show the data* table.
- `{% diagram name %}` and `{% chart name %}` place a figure with one line. `python -m blueprint.charts` draws the charts from `data/`, in both themes, with data snapshots.

### Build and checks
- Bezel Charts pinned to 1.14.0, with its own Dependabot pull request and the shared Redraw charts workflow.
- New checks: diagrams have a title and description and unique ids, every figure is used, charts match their data, and finished chapters follow the shape.

### Research
- `research/sources.md`: dated, sourced notes on 2026 design trends, phones, payments, booking, search and AI, reviews, speed, accessibility, platforms, UK business websites and UK rules (data protection and cookies, consumer law, accessibility, school publishing duties), each with my take on what it means for the blueprint.
- `data/`: ten chart-ready CSVs (for example UK device share, UK online payment mix, UK business websites by size, accessibility failures 2019 to 2026, Core Web Vitals and platform share). Every row carries its source, link, published date, checked date and an estimate flag.
- New test: every data row needs a source, an `https://` link and valid dates, and my own estimates must be labelled as mine.

### Changed
- The blueprint is written in my voice ("I", "my estimate") throughout.
- The writing checks now cover the research notes and the data notes, and allow organisations' own spellings in their names (such as Pew Research Center).

### Added
- Repo foundations: README, MIT licence, security policy, contribution guide and Dependabot (monthly, grouped).
- The site: chapters written in Markdown in `content/`, built by `python -m blueprint.build` into a multi-page site in `docs/` for GitHub Pages. It has a chapter menu, an "On this page" list, previous and next links, a search box, light and dark themes, and a menu that folds away on phones.
- Outlines for all 11 chapters, each marked "Being written" until it's done.
- Self-hosted Inter and JetBrains Mono fonts (SIL Open Font Licence), so visiting the site sends nothing to a font CDN.
- A sitemap, a 404 page and canonical links.
- Checks (CI, with a status badge): lint, British spelling, no em dashes, chapter details, every internal link and anchor, basic accessibility (one main heading per page, alt text, page language) and that `docs/` matches a fresh build.

[Unreleased]: https://github.com/ShazMoghaddam/website-blueprint/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/ShazMoghaddam/website-blueprint/releases/tag/v1.0.0
