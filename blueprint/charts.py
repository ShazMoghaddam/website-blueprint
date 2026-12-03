"""Draw the charts with Bezel Charts and save them to charts/.

Run it with `python -m blueprint.charts`, before `python -m blueprint.build`.

Each chart is drawn twice, once for the light theme and once for the dark, because a saved SVG
has fixed colours. The site shows whichever matches the reader's setting. For every chart this
writes:

- `charts/<name>-light.svg` and `charts/<name>-dark.svg`: the drawings.
- `charts/<name>-light.spec.json` and `charts/<name>-dark.spec.json`: the data snapshots that the
  shared Redraw charts workflow uses to tell a new look from new data.
- `charts/<name>.json`: what the site needs around the drawing: the caption, the source line, the
  alt text and the data as a table, so readers (and screen readers) can see the exact values.

The output is the same every time for the same data, so CI can check `charts/` is up to date.
"""

from __future__ import annotations

import csv
import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import bezel_charts as bc

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "charts"

# Bold, colour-blind-safe colours per theme. Muted for "nothing here", blue and orange for the rest.
THEMES = {
    "light": {"none": "#E4E1D8", "blue": "#2F7FD8", "orange": "#E0601B"},
    "dark": {"none": "#262D3D", "blue": "#4DA3FF", "orange": "#FF8A4C"},
}


@dataclass
class Table:
    columns: list[str]
    rows: list[list[str]]


@dataclass
class ChartDef:
    name: str
    caption: str
    source: str
    draw: Callable[[str], tuple[bc.Chart, Table]]


def read(name: str) -> list[dict]:
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def in_order(values) -> list:
    """Unique values in the order they first appear in the data file."""
    return list(dict.fromkeys(values))


# ---------------------------------------------------------------- the charts

MODULE_LEVELS = ["Not needed", "Optional", "Core"]


def modules_matrix(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("business-modules.csv")
    businesses = in_order(r["business_type"] for r in rows)
    modules = in_order(r["module"] for r in rows)
    level = {(r["business_type"], r["module"]): r["level"] for r in rows}
    grid = [[level[(b, m)] for m in modules] for b in businesses]
    c = THEMES[theme]
    chart = bc.matrix(
        grid,
        rows=businesses,
        labels=modules,
        levels=MODULE_LEVELS,
        color=f"{c['none']},{c['blue']},{c['orange']}",
        heading="Which modules each business needs · my estimate",
        theme=theme,
        width=720,
        id=f"modules-matrix-{theme}",
    )
    table_rows = [[b, *g] for b, g in zip(businesses, grid, strict=True)]
    return chart, Table(["Business", *modules], table_rows)


CHARTS = [
    ChartDef(
        name="modules-matrix",
        caption=(
            "Which modules each type of business needs. Orange is core (the site isn't doing its "
            "job without it), blue is optional (worth adding for some) and grey is not needed."
        ),
        source="My estimate, December 2026, from building and planning sites like these.",
        draw=modules_matrix,
    ),
]


# ---------------------------------------------------------------- saving


def draw_all(out: Path = OUT) -> list[str]:
    out.mkdir(exist_ok=True)
    written = []
    for chart in CHARTS:
        meta = {"name": chart.name, "caption": chart.caption, "source": chart.source}
        for theme in THEMES:
            drawn, table = chart.draw(theme)
            drawn.save(str(out / f"{chart.name}-{theme}.svg"), spec=True)
            meta.setdefault("alt", drawn.alt)
            meta.setdefault("width", drawn.width)
            meta.setdefault("height", drawn.height)
            meta.setdefault("table", {"columns": table.columns, "rows": table.rows})
        (out / f"{chart.name}.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        written.append(chart.name)
    return written


def main() -> None:
    names = draw_all()
    print(f"Drew {len(names)} chart(s) into charts/: {', '.join(names)}")


if __name__ == "__main__":
    main()
