# Contributing

Thanks for your interest. Issues and pull requests are welcome, especially corrections, out-of-date figures and broken links.

## Getting set up

```bash
pip install -e ".[dev]"
python -m blueprint.charts     # draws the charts into charts/
python -m blueprint.build      # writes the site to docs/
python -m http.server -d docs  # then open http://localhost:8000
```

## Before you open a pull request

```bash
ruff check .
ruff format .
pytest
python -m blueprint.charts
python -m blueprint.build      # commit the updated charts/ and docs/ with your change
```

CI runs the same checks, and fails if `charts/` or `docs/` doesn't match a fresh build.

## Writing rules

The tests check the first two automatically.

- **British spelling:** colour, organise, licence (the noun), centre.
- **No em dashes.** Use a full stop, a comma, a colon or brackets instead.
- **Written as me, in plain English, outcome first.** First person ("I build…", "my estimate"). Say what something does for the business before how it works.
- **Every figure has a source with a date.** Link the source and say when it was published or checked, for example "(Ofcom, 2026)". Figures used in charts go in `data/` with a source and date on every row; see [data/README.md](data/README.md). The tests check this.
- **My own estimates are labelled.** If a number is a judgement rather than a sourced fact, say so: "My estimate:".
- **Example businesses are fictional.** Any resemblance to a real business is a mistake. Please tell me.

## How a chapter works

Chapters live in `content/` as Markdown files. The number at the front of the file name sets the order. The rest of the name becomes the page address, so `03-design-and-ux.md` is published at `/design-and-ux/`.

Each file starts with a short header:

```yaml
---
title: Design and user experience
summary: One sentence shown on the home page and in search results.
status: draft        # draft or ready
---
```

- `status: draft` adds a "Being written" badge to the chapter in the menu and on the page.
- `status: ready` also needs an `in_short:` list in the header, and the chapter must end with `## For the three examples`, `## Questions to ask the client` and `## Sources`, in that order. A reference page such as the glossary adds `kind: reference` to its header and only needs to end with `## Sources`.
- To link to another chapter, link to its file: `[the module menu](02-modules.md#hybrids)`. The build turns that into the right page address, and the tests fail if the file or the `#heading` doesn't exist.

## Adding a diagram

1. Draw it as an SVG in `diagrams/`, named like `booking-flow.svg`. Use the classes in `blueprint/assets/site.css` (`dg-box`, `dg-acc`, `dg-link` and so on) instead of fixed colours, so it follows light and dark mode.
2. Give it `role="img"`, a `<title>` and a full `<desc>` that says in words what the diagram shows, linked with `aria-labelledby`.
3. Start every `id` inside it with a short prefix of its own (`sys-`, `fab-`), because several diagrams can share a page.
4. Place it in a chapter with `{% diagram booking-flow %}` on a line of its own. The `<title>` becomes the caption.

## Adding a phone mockup

1. Write it as HTML in `mockups/`, designed at a real phone width (375 pixels), using the `.mock` classes in `blueprint/assets/site.css`. Give the brand its own light and dark colours.
2. The root element needs `role="img"`, an `aria-label` that describes the whole screen in words, and a short `data-caption`. Use plain `div` and `span` elements only, with no links or buttons, because the mockup is a picture of a screen, not a working one.
3. Place one or more side by side with `{% mockups first-name second-name %}`. A Bezel tile (`<bezel-clock>`, `<bezel-calendar>`) or an Orbs canvas (`<canvas data-orb>`) inside a mockup loads its script on that page automatically.
4. Photos go in `mockups/photos/` as WebP, sized for the slot and with **all metadata removed** (it can include where a photo was taken). Write their paths as `{{root}}assets/photos/name.webp`; the build fills in the right path for the page. Give them `alt=""`, since the mockup's own description covers them.

## Adding a chart

1. Put the data in `data/` with a source and date on every row (see [data/README.md](data/README.md)).
2. Add a drawing function and a `ChartDef` to `CHARTS` in `blueprint/charts.py`, with a caption and a source line. Use the theme colours in `THEMES`, and give each chart a different type and bold colours where it suits the data.
3. Run `python -m blueprint.charts`, then place it with `{% chart name %}` on a line of its own.

The tests fail if a diagram or chart isn't used anywhere, has no description, or if `charts/` doesn't match the data.

## Style for code

- Plain, clear names and short docstrings that explain why, not just what.
- No new dependencies without a good reason. The site has to stay fast and private.
