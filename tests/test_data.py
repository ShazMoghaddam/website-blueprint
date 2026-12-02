"""Every figure in data/ has a source and a date, and my own estimates are labelled as estimates."""

import csv
import re
from pathlib import Path

import pytest

DATA = Path(__file__).resolve().parent.parent / "data"
FILES = sorted(DATA.glob("*.csv"))
PROVENANCE = ("estimate", "source", "source_url", "published", "checked")
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MY_ESTIMATE = "Shaz Moghaddam (my estimate)"


def rows(path: Path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def test_there_is_data():
    assert FILES, "no CSV files in data/"


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.name)
def test_every_row_has_a_source_and_date(path):
    data = rows(path)
    assert data, f"{path.name} has no rows"
    missing_cols = [c for c in PROVENANCE if c not in data[0]]
    assert not missing_cols, f"{path.name} is missing columns: {', '.join(missing_cols)}"
    problems = []
    for n, r in enumerate(data, 2):  # line 1 is the header
        empty = [k for k, v in r.items() if k is None or v is None]
        if empty:
            problems.append(f"line {n}: wrong number of values")
            continue
        if r["estimate"] not in ("yes", "no"):
            problems.append(f"line {n}: estimate must be yes or no")
        if not r["source"].strip():
            problems.append(f"line {n}: no source")
        if not r["source_url"].startswith("https://"):
            problems.append(f"line {n}: source_url must start with https://")
        if not DATE.match(r["published"]):
            problems.append(f"line {n}: published must be YYYY, YYYY-MM or YYYY-MM-DD")
        if not DAY.match(r["checked"]):
            problems.append(f"line {n}: checked must be YYYY-MM-DD")
        if r["estimate"] == "yes" and r["source"] != MY_ESTIMATE:
            problems.append(f"line {n}: an estimate's source must be '{MY_ESTIMATE}'")
        if r["estimate"] == "no" and r["source"] == MY_ESTIMATE:
            problems.append(f"line {n}: my own estimate must be marked estimate=yes")
    assert not problems, f"{path.name}:\n" + "\n".join(problems)


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.name)
def test_percentages_are_in_range(path):
    for r in rows(path):
        for k, v in r.items():
            if k.endswith("_pct") and v:
                assert 0 <= float(v) <= 100, f"{path.name}: {k}={v} is not a percentage"


def test_every_data_file_is_listed_in_the_readme():
    readme = (DATA / "README.md").read_text(encoding="utf-8")
    unlisted = [p.name for p in FILES if f"`{p.name}`" not in readme]
    assert not unlisted, f"add these to data/README.md: {', '.join(unlisted)}"
