# Contributing

Thanks for your interest. Issues and pull requests are welcome, especially corrections, out-of-date figures and broken links.

## Getting set up

```bash
pip install -e ".[dev]"
python -m blueprint.build      # writes the site to docs/
python -m http.server -d docs  # then open http://localhost:8000
```

## Before you open a pull request

```bash
ruff check .
ruff format .
pytest
python -m blueprint.build      # commit the updated docs/ with your change
```

CI runs the same checks, and fails if `docs/` doesn't match a fresh build.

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
- To link to another chapter, link to its file: `[the module menu](02-modules.md#hybrids)`. The build turns that into the right page address, and the tests fail if the file or the `#heading` doesn't exist.

## Style for code

- Plain, clear names and short docstrings that explain why, not just what.
- No new dependencies without a good reason. The site has to stay fast and private.
