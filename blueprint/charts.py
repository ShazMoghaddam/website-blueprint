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
    "light": {
        "none": "#E4E1D8",
        "blue": "#2F7FD8",
        "orange": "#E0601B",
        "purple": "#7A4FD6",
        "green": "#1E9E6A",
        "pink": "#D6407A",
        "teal": "#0F8FA0",
    },
    "dark": {
        "none": "#262D3D",
        "blue": "#4DA3FF",
        "orange": "#FF8A4C",
        "purple": "#A98BFF",
        "green": "#3DD39A",
        "pink": "#FF6FA8",
        "teal": "#3CC8DA",
    },
}


def colours(theme: str, *names: str) -> str:
    return ",".join(THEMES[theme][n] for n in names)


def cited(rows: list[dict]) -> str:
    """A source line from the data rows: each source once, with its date."""
    seen = in_order((r["source"], r["published"]) for r in rows)
    return "; ".join(f"{name}, {date}" for name, date in seen) + "."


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


def device_share(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-device-share.csv")
    labels = [r["device"] for r in rows]
    values = [float(r["share_pct"]) for r in rows]
    chart = bc.donut(
        values,
        labels=labels,
        color=colours(theme, "orange", "blue", "purple"),
        heading="UK web traffic by device · November 2026",
        suffix="%",
        decimals=1,
        theme=theme,
        id=f"device-share-{theme}",
    )
    return chart, Table(
        ["Device", "Share of page views"],
        [[name, f"{v}%"] for name, v in zip(labels, values, strict=True)],
    )


def accessibility_trend(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("accessibility-failures.csv")
    years = [r["year"] for r in rows]
    values = [float(r["pages_with_failures_pct"]) for r in rows]
    chart = bc.line(
        values,
        labels=years,
        min=90,
        max=100,
        suffix="%",
        decimals=1,
        color=THEMES[theme]["pink"],
        notes="2025:Best year so far",
        heading="Home pages with detectable accessibility failures",
        theme=theme,
        width=720,
        id=f"accessibility-trend-{theme}",
    )
    return chart, Table(
        ["Year", "Pages with failures"], [[y, f"{v}%"] for y, v in zip(years, values, strict=True)]
    )


def accessibility_failures(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("accessibility-top-failures-2026.csv")
    labels = [r["failure"] for r in rows]
    values = [float(r["pages_pct"]) for r in rows]
    chart = bc.bars(
        values,
        labels=labels,
        horizontal=True,
        show_values=True,
        suffix="%",
        decimals=1,
        color=colours(theme, "pink", "orange", "purple", "blue", "teal", "green"),
        heading="The six most common failures · share of pages, 2026",
        theme=theme,
        width=720,
        id=f"accessibility-failures-{theme}",
    )
    return chart, Table(
        ["Failure", "Share of pages"],
        [[name, f"{v}%"] for name, v in zip(labels, values, strict=True)],
    )


def core_web_vitals(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("core-web-vitals.csv")
    years = in_order(r["year"] for r in rows)
    devices = in_order(r["device"] for r in rows)
    value = {(r["year"], r["device"]): float(r["good_cwv_pct"]) for r in rows}
    series = [[value[(y, d)] for y in years] for d in devices]
    chart = bc.bars(
        series,
        series=devices,
        labels=years,
        show_values=True,
        suffix="%",
        max=100,
        color=colours(theme, "orange", "blue"),
        heading="Sites with good Core Web Vitals",
        theme=theme,
        width=720,
        id=f"core-web-vitals-{theme}",
    )
    table = [[y, *[f"{value[(y, d)]:g}%" for d in devices]] for y in years]
    return chart, Table(["Year", *devices], table)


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
    ChartDef(
        name="device-share",
        caption=(
            "More than half of UK web traffic is on phones, "
            "so every page is designed for a phone first."
        ),
        source=cited(read("uk-device-share.csv")),
        draw=device_share,
    ),
    ChartDef(
        name="accessibility-trend",
        caption=(
            "The share of the top million home pages with failures that an automatic check "
            "can find. It fell slowly for years, then rose again in 2026. The scale starts at 90%."
        ),
        source=cited(read("accessibility-failures.csv")),
        draw=accessibility_trend,
    ),
    ChartDef(
        name="accessibility-failures",
        caption=(
            "The same six failures top the list every year, "
            "and every one is cheap to avoid when it's built in."
        ),
        source=cited(read("accessibility-top-failures-2026.csv")),
        draw=accessibility_failures,
    ),
    ChartDef(
        name="core-web-vitals",
        caption=(
            "Core Web Vitals are Google's measures of loading, responsiveness and stability. "
            "Fewer than half of sites pass them on phones."
        ),
        source=cited(read("core-web-vitals.csv")),
        draw=core_web_vitals,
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
