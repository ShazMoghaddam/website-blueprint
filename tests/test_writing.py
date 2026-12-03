"""Writing rules: British spelling and no em dashes, in everything a reader sees.

Code (fenced blocks and `inline code`), web addresses and HTML tags are skipped, so CSS words like
`color` and product names written as code don't count. To use a US spelling on purpose, such as a
button label in someone else's product, put it in backticks.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

# Built output, caches and other people's code (the vendored Bezel tiles script) aren't checked.
SKIP = {".git", "docs", "vendor", ".pytest_cache", ".ruff_cache"}

# Everything a reader sees, plus the code (em dashes count everywhere).
PROSE = sorted(
    [
        *ROOT.glob("content/*.md"),
        *ROOT.glob("*.md"),
        *ROOT.glob("research/*.md"),
        *ROOT.glob("data/*.md"),
        *ROOT.glob("blueprint/templates/*.html"),
        *ROOT.glob("mockups/*.html"),
    ]
)
ALL_TEXT = sorted(
    p
    for p in ROOT.rglob("*")
    if p.is_file()
    and p.suffix in {".md", ".py", ".html", ".css", ".js", ".yml", ".toml", ".json", ".txt"}
    and not SKIP & set(p.relative_to(ROOT).parts)
)

EM_DASH = "\u2014"  # written as a code so this file passes its own check

# Names of organisations and reports keep their own spelling.
PROPER_NAMES = ("Pew Research Center", "Consumer Search Behavior")

# US spelling -> British spelling. Checked as whole words, ignoring case.
US_TO_UK = {
    r"color(s|ed|ful|ing)?": "colour",
    r"favor(s|ed|ite|ites|able)?": "favour",
    r"behavior(s|al)?": "behaviour",
    r"honor(s|ed)?": "honour",
    r"labor": "labour",
    r"neighbor(s|hood)?": "neighbour",
    r"center(s|ed)?": "centre",
    r"gray": "grey",
    r"catalog(s)?": "catalogue",
    r"dialog(s)?": "dialogue",
    r"enroll(s|ed|ing|ment)?": "enrol",
    r"fulfill(s|ment)?": "fulfil",
    r"(cancel|travel|label|model|fuel)(ed|ing)": "double the l: cancelled, travelling",
    r"defense": "defence",
    r"offense": "offence",
    r"(analy|organi|optimi|customi|prioriti|recogni|reali|minimi|maximi|summari|categori|"
    r"apologi|personali|standardi|visuali|utili|emphasi|authori|finali|speciali|digiti|"
    r"moneti|synchroni)z\w*": "-ise or -yse",
}
US = re.compile(r"\b(" + "|".join(f"(?:{k})" for k in US_TO_UK) + r")\b", re.IGNORECASE)


def prose_lines(path: Path):
    """Yield (line number, text) with code, links and tags removed."""
    in_fence = False
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = re.sub(r"`[^`]*`", " ", line)
        line = re.sub(r"\]\([^)]*\)", "]", line)  # Markdown link targets
        line = re.sub(r"https?://\S+", " ", line)
        line = re.sub(r"<[^>]*>", " ", line)
        line = re.sub(r"\$\{\w+\}", " ", line)  # template placeholders
        for name in PROPER_NAMES:
            line = line.replace(name, " ")
        yield n, line


@pytest.mark.parametrize("path", ALL_TEXT, ids=lambda p: str(p.relative_to(ROOT)))
def test_no_em_dashes(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    bad = [n for n, line in enumerate(lines, 1) if EM_DASH in line]
    assert not bad, (
        f"{path.relative_to(ROOT)} has an em dash on line(s) {bad}. "
        "Use a full stop, comma, colon or brackets instead."
    )


@pytest.mark.parametrize("path", PROSE, ids=lambda p: str(p.relative_to(ROOT)))
def test_british_spelling(path):
    problems = [
        f"line {n}: '{m.group(0)}'" for n, line in prose_lines(path) for m in US.finditer(line)
    ]
    assert not problems, (
        f"{path.relative_to(ROOT)} uses US spelling ({', '.join(problems)}). "
        "Use British spelling, or put it in `backticks` if it's a name or code."
    )


def test_spelling_rule_catches_us_and_allows_uk():
    for word in ["color", "Colors", "organize", "optimization", "analyzed", "canceled", "center"]:
        assert US.search(word), word
    for word in ["colour", "organise", "optimisation", "analysed", "cancelled", "centre", "size"]:
        assert not US.search(word), word
