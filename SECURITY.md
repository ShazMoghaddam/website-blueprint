# Security policy

## Reporting a problem

If you find a security issue, such as an unsafe dependency, a script on the site that could be abused, or a way to make the build run untrusted code, please report it privately through [GitHub's private vulnerability reporting](https://github.com/ShazMoghaddam/website-blueprint/security/advisories/new) rather than opening a public issue.

You can expect a reply within a week.

## What the site does and doesn't do

- The site is static HTML served by GitHub Pages. It has no logins, no forms, no cookies and no tracking.
- Fonts are served from this repo, not a font CDN, so a visit sends nothing to third parties.
- The search box (`blueprint/assets/site.js`) reads `search.json` from the same site and never sends what you type anywhere.
- Pages with phone mockups also load the Bezel tiles script (`blueprint/assets/vendor/bezel-tiles-2.3.0.min.js`, MIT), served from this site. Only its clock and calendar are used, and they work entirely in the browser. Its weather tile, which would contact a weather service, isn't used. To update it, replace the file with the new release's `dist/bezel.min.js`, rename it to the new version and update `BEZEL_TILES` in `blueprint/build.py`.
- The same pages load Orbs (`blueprint/assets/vendor/orbs-1.8.0.min.js`, MIT), which draws dot animations on a canvas and makes no network requests. Update it the same way, with `ORBS` in `blueprint/build.py`.
- Photos have all their metadata removed (camera details, dates and any location) before they're added. A test checks this.
- The build needs no secrets.

## Supported versions

Only the latest version on `main` is supported.
