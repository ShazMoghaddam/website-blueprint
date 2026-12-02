# Changelog

All notable changes to this project are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [semantic versioning](https://semver.org/).

## [Unreleased]

### Added
- Repo foundations: README, MIT licence, security policy, contribution guide and Dependabot (monthly, grouped).
- The site: chapters written in Markdown in `content/`, built by `python -m blueprint.build` into a multi-page site in `docs/` for GitHub Pages. It has a chapter menu, an "On this page" list, previous and next links, a search box, light and dark themes, and a menu that folds away on phones.
- Outlines for all 11 chapters, each marked "Being written" until it's done.
- Self-hosted Inter and JetBrains Mono fonts (SIL Open Font Licence), so visiting the site sends nothing to a font CDN.
- A sitemap, a 404 page and canonical links.
- Checks (CI, with a status badge): lint, British spelling, no em dashes, chapter details, every internal link and anchor, basic accessibility (one main heading per page, alt text, page language) and that `docs/` matches a fresh build.
