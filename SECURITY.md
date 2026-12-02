# Security policy

## Reporting a problem

If you find a security issue, such as an unsafe dependency, a script on the site that could be abused, or a way to make the build run untrusted code, please report it privately through [GitHub's private vulnerability reporting](https://github.com/ShazMoghaddam/website-blueprint/security/advisories/new) rather than opening a public issue.

You can expect a reply within a week.

## What the site does and doesn't do

- The site is static HTML served by GitHub Pages. It has no logins, no forms, no cookies and no tracking.
- Fonts are served from this repo, not a font CDN, so a visit sends nothing to third parties.
- The only script is the small search box (`blueprint/assets/site.js`). It reads `search.json` from the same site and never sends what you type anywhere.
- The build needs no secrets.

## Supported versions

Only the latest version on `main` is supported.
