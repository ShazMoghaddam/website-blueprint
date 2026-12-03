"""Diagrams and charts: readable by screen readers, used somewhere, and up to date with the data."""

import json
import re
from pathlib import Path

import pytest

from blueprint import build as b
from blueprint import charts as c

ROOT = Path(__file__).resolve().parent.parent
DIAGRAMS = sorted((ROOT / "diagrams").glob("*.svg"))
CONTENT = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "content").glob("*.md"))


@pytest.mark.parametrize("path", DIAGRAMS, ids=lambda p: p.name)
def test_diagram_is_described_for_screen_readers(path):
    svg = path.read_text(encoding="utf-8")
    assert re.search(r"<title id=\"[^\"]+\">[^<]+</title>", svg), "needs a <title> with an id"
    assert re.search(r"<desc id=\"[^\"]+\">[^<]{80,}</desc>", svg), "needs a full <desc>"
    assert 'role="img"' in svg and "aria-labelledby" in svg


def test_diagram_ids_dont_clash():
    """Diagrams sit in the page itself, so two diagrams on one page must not share an id."""
    seen: dict[str, str] = {}
    for path in DIAGRAMS:
        for i in re.findall(r'\bid="([^"]+)"', path.read_text(encoding="utf-8")):
            assert i not in seen, f"id {i} is in both {seen.get(i)} and {path.name}"
            seen[i] = path.name


@pytest.mark.parametrize("path", DIAGRAMS, ids=lambda p: p.name)
def test_every_diagram_is_used(path):
    assert f"{{% diagram {path.stem} %}}" in CONTENT, f"{path.name} isn't placed in any chapter"


@pytest.mark.parametrize("chart", c.CHARTS, ids=lambda ch: ch.name)
def test_every_chart_is_used_and_complete(chart):
    assert f"{{% chart {chart.name} %}}" in CONTENT, f"{chart.name} isn't placed in any chapter"
    meta = json.loads((ROOT / "charts" / f"{chart.name}.json").read_text(encoding="utf-8"))
    for key in ("caption", "source", "alt", "table"):
        assert meta.get(key), f"{chart.name}: no {key}"
    for theme in c.THEMES:
        assert (ROOT / "charts" / f"{chart.name}-{theme}.svg").exists()
        assert (ROOT / "charts" / f"{chart.name}-{theme}.spec.json").exists()


def test_charts_match_the_data(tmp_path):
    """The committed charts/ must be redrawn and committed with every data change."""
    c.draw_all(out=tmp_path)
    committed = ROOT / "charts"
    drawn = {p.name for p in tmp_path.iterdir()}
    assert drawn == {p.name for p in committed.iterdir()}, "charts/ is out of date"
    stale = [n for n in drawn if (tmp_path / n).read_bytes() != (committed / n).read_bytes()]
    names = ", ".join(sorted(stale))
    assert not stale, f"charts/ is out of date ({names}): run python -m blueprint.charts"


def test_unknown_figures_stop_the_build(tmp_path):
    content = tmp_path / "content"
    content.mkdir()
    (content / "index.md").write_text("---\ntitle: Home\nsummary: Hi.\nstatus: ready\n---\n\nHi\n")
    (content / "01-a.md").write_text(
        "---\ntitle: A\nsummary: A.\nstatus: draft\n---\n\n{% diagram no-such-thing %}\n"
    )
    with pytest.raises(b.BuildError, match="no diagram called no-such-thing"):
        b.build(out=tmp_path / "out", content=content)


MOCKUPS = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "mockups").glob("*.html"))


@pytest.mark.parametrize("name", list(c.MOCK_CHARTS), ids=str)
def test_every_mockup_chart_is_used(name):
    assert f"{{{{chart:{name}}}}}" in MOCKUPS, f"mockup chart {name} isn't placed in any mockup"
