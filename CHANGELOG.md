# Changelog

All notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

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
