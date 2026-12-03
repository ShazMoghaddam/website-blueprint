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


def payment_mix(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-online-payment-mix.csv")
    years = in_order(r["year"] for r in rows)
    methods = in_order(r["method"] for r in rows)
    share = {(r["method"], r["year"]): float(r["share_pct"]) for r in rows}
    labels = [
        f"{y} forecast" if any(r["kind"] == "forecast" and r["year"] == y for r in rows) else y
        for y in years
    ]
    chart = bc.bars(
        [[share[(m, y)] for y in years] for m in methods],
        series=methods,
        labels=labels,
        stacked=True,
        horizontal=True,
        suffix="%",
        color=colours(theme, "orange", "blue", "teal", "purple", "green", "none"),
        heading="How the UK pays online · share of spending",
        theme=theme,
        width=720,
        id=f"payment-mix-{theme}",
    )
    table = [[m, *[f"{share[(m, y)]:g}%" for y in years]] for m in methods]
    return chart, Table(["Method", *labels], table)


def ai_summaries(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("search-ai-summaries.csv")
    actions = [r["next_action"] for r in rows]
    with_ = [float(r["with_ai_summary_pct"]) for r in rows]
    without = [float(r["without_ai_summary_pct"]) for r in rows]
    chart = bc.bars(
        [without, with_],
        series=["No AI summary", "With an AI summary"],
        labels=actions,
        show_values=True,
        suffix="%",
        color=colours(theme, "blue", "pink"),
        heading="What people did next on Google · share of visits",
        theme=theme,
        width=720,
        id=f"ai-summaries-{theme}",
    )
    table = [[a, f"{w:g}%", f"{v:g}%"] for a, w, v in zip(actions, without, with_, strict=True)]
    return chart, Table(["Next action", "No AI summary", "With an AI summary"], table)


def local_discovery(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("local-discovery.csv")
    years = in_order(r["year"] for r in rows)
    measures = in_order(r["measure"] for r in rows)
    share = {(r["measure"], r["year"]): float(r["share_pct"]) for r in rows}
    chart = bc.bars(
        [[share[(m, y)] for m in measures] for y in years],
        series=years,
        labels=measures,
        horizontal=True,
        show_values=True,
        suffix="%",
        max=100,
        color=colours(theme, "none", "purple"),
        heading="How people find and check local businesses",
        theme=theme,
        width=720,
        id=f"local-discovery-{theme}",
    )
    table = [[m, *[f"{share[(m, y)]:g}%" for y in years]] for m in measures]
    return chart, Table(["Measure", *years], table)


def passkeys(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("passkeys.csv")[::-1]  # newest ring outside
    years = [r["year"] for r in rows]
    values = [float(r["signins_with_passkey_pct"]) for r in rows]
    chart = bc.ring(
        values,
        labels=years,
        color=colours(theme, "green", "teal"),
        heading="Sign-ins using a passkey",
        theme=theme,
        id=f"passkeys-{theme}",
    )
    return chart, Table(
        ["Year", "Sign-ins using a passkey"],
        [[y, f"{v:g}%"] for y, v in zip(years, values, strict=True)],
    )


def checkout_reasons(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("checkout-abandonment.csv")
    labels = [r["reason"] for r in rows]
    values = [float(r["share_pct"]) for r in rows]
    # Orange for what a better checkout fixes, blue for what's down to the business itself.
    pick = {"The business": "blue"}
    chart = bc.bars(
        values,
        labels=labels,
        horizontal=True,
        show_values=True,
        suffix="%",
        color=",".join(THEMES[theme][pick.get(r["fixed_by"], "orange")] for r in rows),
        heading="Why people give up at checkout · US shoppers",
        theme=theme,
        width=720,
        id=f"checkout-reasons-{theme}",
    )
    table = [[r["reason"], f"{float(r['share_pct']):g}%", r["fixed_by"]] for r in rows]
    return chart, Table(["Reason", "Share of shoppers", "Fixed by (my grouping)"], table)


def abandonment_rate(theme: str) -> tuple[bc.Chart, Table]:
    row = read("cart-abandonment-rate.csv")[0]
    value = float(row["value_pct"])
    c = THEMES[theme]
    chart = bc.gauge(
        value,
        suffix="%",
        decimals=0,
        color=c["pink"],
        heading="Baskets that are never bought",
        theme=theme,
        id=f"abandonment-rate-{theme}",
    )
    return chart, Table(["Measure", "Value"], [[row["measure"], f"{value:g}%"]])


PLATFORM_GROUP = {
    "WordPress": "Open source, hosted anywhere",
    "Joomla": "Open source, hosted anywhere",
    "Shopify": "Shop platform",
    "Wix": "Website builder",
    "Squarespace": "Website builder",
    "Webflow": "Website builder",
    "Duda": "Website builder",
}


KIND_COLOUR = {
    "Open source, hosted anywhere": "blue",
    "Shop platform": "orange",
    "Website builder": "purple",
    "Other platforms": "none",
}


def cms_share(theme: str) -> tuple[bc.Chart, Table]:
    rows = [r for r in read("cms-share.csv") if r["cms_share_pct"]]
    names = [r["platform"] for r in rows]
    values = [float(r["cms_share_pct"]) for r in rows]
    # The data lists the biggest platforms; the rest of the sites using a known platform are
    # spread across hundreds of smaller ones.
    names.append("All other platforms")
    values.append(round(100 - sum(values), 1))
    kinds = [PLATFORM_GROUP.get(n, "Other platforms") for n in names]
    chart = bc.bars(
        values,
        labels=names,
        horizontal=True,
        show_values=True,
        suffix="%",
        decimals=1,
        color=",".join(THEMES[theme][KIND_COLOUR[k]] for k in kinds),
        heading="Sites using a known platform, by platform",
        theme=theme,
        width=720,
        id=f"cms-share-{theme}",
    )
    table = [[n, k, f"{v:g}%"] for n, k, v in zip(names, kinds, values, strict=True)]
    return chart, Table(["Platform", "Kind (my grouping)", "Share"], table)


def shopify_apps(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("shopify-apps-per-store.csv")
    labels = [r["apps_detected"] for r in rows]
    values = [int(r["stores"]) for r in rows]
    chart = bc.bars(
        values,
        labels=labels,
        show_values=True,
        color=colours(theme, "teal", "blue", "purple", "orange", "pink"),
        heading="Shopify stores by number of apps on the page",
        theme=theme,
        width=640,
        id=f"shopify-apps-{theme}",
    )
    return chart, Table(
        ["Apps detected", "Stores"], [[a, str(v)] for a, v in zip(labels, values, strict=True)]
    )


OPTION_LEVELS = ["Weak", "OK", "Strong"]


def build_options(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("build-options.csv")
    options = in_order(r["option"] for r in rows)
    criteria = in_order(r["criterion"] for r in rows)
    level = {(r["option"], r["criterion"]): r["level"] for r in rows}
    grid = [[level[(o, c)] for c in criteria] for o in options]
    c = THEMES[theme]
    chart = bc.matrix(
        grid,
        rows=options,
        labels=criteria,
        levels=OPTION_LEVELS,
        color=f"{c['pink']},{c['blue']},{c['green']}",
        heading="How the five routes compare · my estimate",
        theme=theme,
        width=760,
        id=f"build-options-{theme}",
    )
    return chart, Table(["Route", *criteria], [[o, *g] for o, g in zip(options, grid, strict=True)])


def cyber_breaches(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-cyber-breaches.csv")
    labels = [r["business_size"] for r in rows]
    values = [float(r["share_pct"]) for r in rows]
    chart = bc.bars(
        values,
        labels=labels,
        show_values=True,
        suffix="%",
        color=colours(theme, "orange", "teal", "blue", "purple", "pink"),
        heading="UK businesses hit by a breach or attack in a year",
        theme=theme,
        width=720,
        id=f"cyber-breaches-{theme}",
    )
    return chart, Table(
        ["Business size", "Share with a breach or attack"],
        [[n, f"{v:g}%"] for n, v in zip(labels, values, strict=True)],
    )


def cyber_controls(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-cyber-controls.csv")
    labels = [r["control"] for r in rows]
    values = [float(r["share_pct"]) for r in rows]
    # Green for what a well-built site and dashboard cover, blue for the business's own habits.
    pick = {"The website": "green", "The business": "blue"}
    chart = bc.bars(
        values,
        labels=labels,
        horizontal=True,
        show_values=True,
        suffix="%",
        color=",".join(THEMES[theme][pick[r["covered_by"]]] for r in rows),
        heading="UK businesses with each basic security control",
        theme=theme,
        width=720,
        id=f"cyber-controls-{theme}",
    )
    table = [[r["control"], f"{float(r['share_pct']):g}%", r["covered_by"]] for r in rows]
    return chart, Table(["Control", "Share of businesses", "Covered by (my grouping)"], table)


def project_timeline(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("project-timeline.csv")
    steps = {r["stage"]: float(r["weeks"]) for r in rows}
    steps["Total"] = 0  # a total bar: the running total of weeks
    c = THEMES[theme]
    chart = bc.waterfall(
        steps,
        totals=["Total"],
        suffix=" wk",
        decimals=1,
        show_values=True,
        color=[c["teal"], c["pink"], c["orange"]],
        heading="A typical bookings site, week by week · my estimate",
        theme=theme,
        width=720,
        id=f"project-timeline-{theme}",
    )
    total = sum(float(r["weeks"]) for r in rows)
    table = [[r["stage"], f"{float(r['weeks']):g}"] for r in rows] + [["Total", f"{total:g}"]]
    return chart, Table(["Stage", "Weeks"], table)


SIZE_SHORT = {
    "All businesses": "All",
    "Sole traders": "Sole traders",
    "Micro (1 to 9 staff)": "Micro",
    "Small (10 to 49)": "Small",
    "Medium (50 to 249)": "Medium",
    "Large (250+)": "Large",
}


def website_management(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-website-management.csv")
    methods = in_order(r["method"] for r in rows)
    sizes = in_order(r["size_band"] for r in rows)
    share = {(r["method"], r["size_band"]): float(r["share_pct"]) for r in rows}
    chart = bc.bars(
        [[share[(m, s)] for s in sizes] for m in methods],
        series=methods,
        labels=[SIZE_SHORT[s] for s in sizes],
        stacked=True,
        suffix="%",
        color=colours(theme, "orange", "blue", "purple", "teal"),
        heading="Who looks after the website · UK businesses",
        theme=theme,
        width=720,
        id=f"website-management-{theme}",
    )
    table = [[m, *[f"{share[(m, s)]:g}%" for s in sizes]] for m in methods]
    return chart, Table(["Who looks after it", *sizes], table)


def wordpress_vulnerabilities(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("wordpress-vulnerabilities.csv")
    years = [r["year"] for r in rows]
    values = [int(r["new_vulnerabilities"]) for r in rows]
    # Drawn in thousands so the axis reads 0, 5k, 10k, 15k (the table keeps the exact counts).
    chart = bc.area(
        [v / 1000 for v in values],
        labels=years,
        suffix="k",
        decimals=0,
        color=colours(theme, "pink"),
        heading="New security flaws found in WordPress and its add-ons, per year",
        theme=theme,
        width=720,
        id=f"wordpress-vulnerabilities-{theme}",
    )
    return chart, Table(
        ["Year", "New vulnerabilities"],
        [[y, f"{v:,}"] for y, v in zip(years, values, strict=True)],
    )


def business_websites(theme: str) -> tuple[bc.Chart, Table]:
    rows = read("uk-business-websites.csv")
    periods = sorted(in_order(r["period"] for r in rows))
    share = {(r["size_band"], r["period"]): float(r["share_pct"]) for r in rows}
    # Only sizes reported in both surveys, so the bars compare like with like.
    sizes = [
        s for s in in_order(r["size_band"] for r in rows) if all((s, p) in share for p in periods)
    ]
    chart = bc.bars(
        [[share[(s, p)] for s in sizes] for p in periods],
        series=periods,
        labels=[SIZE_SHORT[s] for s in sizes],
        show_values=True,
        suffix="%",
        color=colours(theme, "blue", "orange"),
        heading="UK businesses with a website",
        theme=theme,
        width=640,
        id=f"business-websites-{theme}",
    )
    table = [[s, *[f"{share[(s, p)]:g}%" for p in periods]] for s in sizes]
    return chart, Table(["Business size", *periods], table)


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
    ChartDef(
        name="payment-mix",
        caption=(
            "Digital wallets such as Apple Pay and Google Pay already take the biggest share of UK "
            "online spending, and are forecast to reach half of it by 2030. The shares are "
            "rounded, so each bar adds up to 101%."
        ),
        source=cited(read("uk-online-payment-mix.csv")),
        draw=payment_mix,
    ),
    ChartDef(
        name="ai-summaries",
        caption=(
            "When Google showed an AI summary, people clicked a normal result about half as often, "
            "and ended their search more often. US adults, March 2025."
        ),
        source=cited(read("search-ai-summaries.csv")),
        draw=ai_summaries,
    ),
    ChartDef(
        name="local-discovery",
        caption=(
            "Asking AI for a local recommendation went from rare to common in a year, while "
            "Google stayed the main place to check reviews. US adults."
        ),
        source=cited(read("local-discovery.csv")),
        draw=local_discovery,
    ),
    ChartDef(
        name="passkeys",
        caption=(
            "Across the 12 companies in the FIDO Alliance's index, the share of sign-ins made with "
            "a passkey rose by ten points in a year. A useful direction, not a survey of everyone."
        ),
        source=cited(read("passkeys.csv")),
        draw=passkeys,
    ),
    ChartDef(
        name="abandonment-rate",
        caption=(
            "Seven in ten online baskets are never bought. Some of that is people just browsing, "
            "but much of the rest is the checkout's fault."
        ),
        source=cited(read("cart-abandonment-rate.csv")),
        draw=abandonment_rate,
    ),
    ChartDef(
        name="checkout-reasons",
        caption=(
            "Why people who were ready to buy gave up. Orange is what a better checkout fixes, "
            "and blue is down to the business itself (my grouping). People could give more than "
            "one reason."
        ),
        source=cited(read("checkout-abandonment.csv")),
        draw=checkout_reasons,
    ),
    ChartDef(
        name="cms-share",
        caption=(
            "WordPress runs more than half of the sites that use a known platform. Shopify, Wix "
            "and Squarespace follow. Blue is open source, orange is a shop platform, purple is a "
            "website builder and grey is everything else (my grouping). A third of all sites "
            "use no platform that can be detected, which includes custom builds, so they "
            "aren't in this picture."
        ),
        source=cited(read("cms-share.csv")),
        draw=cms_share,
    ),
    ChartDef(
        name="shopify-apps",
        caption=(
            "Most Shopify stores run a handful of apps, and a long tail run ten or more. The "
            "average was nearly six. Only apps that show on the page were counted, so the real "
            "numbers are higher. The groups are mine."
        ),
        source=cited(read("shopify-apps-per-store.csv")),
        draw=shopify_apps,
    ),
    ChartDef(
        name="build-options",
        caption=(
            "How each route does on the things owners care about. Green is strong, blue is "
            "fine and pink is weak. No route is strong everywhere, so the choice comes down to "
            "what the business needs most."
        ),
        source="My estimate, December 2026, from building and planning sites like these.",
        draw=build_options,
    ),
    ChartDef(
        name="cyber-breaches",
        caption=(
            "Four in ten UK businesses found a cyber breach or attack in the past year, most "
            "often a phishing email. Micro is under 10 staff, small 10 to 49, medium 50 to 249 "
            "and large 250 or more. Bigger businesses find more, partly because they look "
            "harder. Only breaches that businesses spotted and reported are counted."
        ),
        source=cited(read("uk-cyber-breaches.csv")),
        draw=cyber_breaches,
    ),
    ChartDef(
        name="cyber-controls",
        caption=(
            "Most businesses have the basics, but fewer than half use two-factor sign-in. Green "
            "is what a well-built site and dashboard take care of, and blue is down to the "
            "business itself (my grouping)."
        ),
        source=cited(read("uk-cyber-controls.csv")),
        draw=cyber_controls,
    ),
    ChartDef(
        name="project-timeline",
        caption=(
            "How the weeks usually add up for a small bookings site, such as Still Room Yoga. "
            "Content and feedback that arrive on time keep it close to this. Late content is "
            "the most common reason a project slips."
        ),
        source="My estimate, December 2026, from building and planning sites like these.",
        draw=project_timeline,
    ),
    ChartDef(
        name="website-management",
        caption=(
            "Most UK businesses share the work on their website or hand it to someone else. "
            "Only about a quarter do it all themselves. Each bar adds up to a little under 100% "
            "because some businesses didn't know."
        ),
        source=cited(read("uk-website-management.csv")),
        draw=website_management,
    ),
    ChartDef(
        name="wordpress-vulnerabilities",
        caption=(
            "The number of new security flaws found each year in WordPress sites has more than "
            "doubled since 2022. Nine in ten were in plugins, the add-ons owners install. That's "
            "why updates can't wait for a quiet month."
        ),
        source=cited(read("wordpress-vulnerabilities.csv")),
        draw=wordpress_vulnerabilities,
    ),
    ChartDef(
        name="business-websites",
        caption=(
            "More UK businesses have a website than two years ago, and the smallest are catching "
            "up fastest. Even so, about a quarter of sole traders still don't have one."
        ),
        source=cited(read("uk-business-websites.csv")),
        draw=business_websites,
    ),
]

# ---------------------------------------------------------------- charts inside mockups
# These show example figures for fictional businesses, so they live here rather than in data/.
# A mockup places one with {{chart:name}}.

MOCK_FIGURES = {
    "wagtail-bookings": ("Bookings this week", [18, 22, 21, 25, 24, 29, 31]),
    "stillroom-revenue": ("Takings · last 8 weeks", [2.1, 2.4, 2.2, 2.6, 2.9, 2.7, 3.1, 3.4]),
}


def mock_spark(name: str, theme: str) -> bc.Chart:
    heading, values = MOCK_FIGURES[name]
    c = THEMES[theme]
    return bc.spark(
        values,
        heading=heading,
        frame="none",
        stat="last",
        color=c["green"] if name.startswith("wagtail") else c["purple"],
        prefix="£" if "revenue" in name else "",
        suffix="k" if "revenue" in name else "",
        decimals=1 if "revenue" in name else 0,
        theme=theme,
        id=f"mock-{name}-{theme}",
    )


def mock_capacity(theme: str) -> bc.Chart:
    c = THEMES[theme]
    return bc.progress(
        [14, 4],
        labels=["Booked", "Free"],
        heading="18:00 Vinyasa · spaces",
        frame="none",
        color=f"{c['purple']},{c['none']}",
        theme=theme,
        id=f"mock-capacity-{theme}",
    )


MOCK_CHARTS: dict[str, Callable[[str], bc.Chart]] = {
    "wagtail-bookings": lambda t: mock_spark("wagtail-bookings", t),
    "stillroom-revenue": lambda t: mock_spark("stillroom-revenue", t),
    "stillroom-capacity": mock_capacity,
}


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
    for name, draw in MOCK_CHARTS.items():
        for theme in THEMES:
            draw(theme).save(str(out / f"mock-{name}-{theme}.svg"), spec=True)
        written.append(f"mock-{name}")
    return written


def main() -> None:
    names = draw_all()
    print(f"Drew {len(names)} chart(s) into charts/: {', '.join(names)}")


if __name__ == "__main__":
    main()
