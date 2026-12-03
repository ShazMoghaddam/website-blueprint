"""Chapter details, and how the build treats links between chapters."""

from pathlib import Path

import pytest

from blueprint import build as b


def test_chapters_load_in_order_with_details():
    pages = b.load_pages()
    assert pages[0].slug == "" and pages[0].file == "index.md"
    assert [p.number for p in pages[1:]] == list(range(1, len(pages)))
    titles = [p.title for p in pages]
    assert len(set(titles)) == len(titles), "two chapters share a title"
    for p in pages:
        assert p.summary.endswith("."), f"{p.file}: the summary should be a full sentence"
        assert len(p.summary) <= 200, f"{p.file}: keep the summary under 200 characters"


def write(folder: Path, name: str, body: str, title: str = "A chapter") -> None:
    folder.joinpath(name).write_text(
        f'---\ntitle: "{title}"\nsummary: One line.\nstatus: draft\n---\n\n{body}\n',
        encoding="utf-8",
    )


@pytest.fixture
def content(tmp_path):
    c = tmp_path / "content"
    c.mkdir()
    write(c, "index.md", "## Welcome\n\nSee [the base](01-base.md#parts).", title="Home")
    write(c, "01-base.md", "## Parts\n\nBack to [the start](index.md). Next: [shop](02-shop.md).")
    write(c, "02-shop.md", "## Shop\n\nSee [parts](01-base.md#parts) and [here](#shop).")
    return c


def test_links_between_chapters_become_page_addresses(content, tmp_path):
    out = tmp_path / "out"
    b.build(out=out, content=content)
    home = (out / "index.html").read_text(encoding="utf-8")
    base = (out / "base" / "index.html").read_text(encoding="utf-8")
    shop = (out / "shop" / "index.html").read_text(encoding="utf-8")
    assert 'href="base/#parts"' in home
    assert 'href="../"' in base and 'href="../shop/"' in base
    assert 'href="../base/#parts"' in shop and 'href="#shop"' in shop


@pytest.mark.parametrize(
    "body, message",
    [
        ("[x](09-missing.md)", "doesn't exist"),
        ("[x](01-base.md#nowhere)", "no such heading"),
        ("# A second title", "use '##'"),
    ],
)
def test_build_stops_on_content_mistakes(content, tmp_path, body, message):
    write(content, "02-shop.md", body)
    with pytest.raises(b.BuildError, match=message):
        b.build(out=tmp_path / "out", content=content)


def test_build_stops_on_bad_headers(content, tmp_path):
    (content / "02-shop.md").write_text("---\ntitle: Shop\n---\n\nText\n", encoding="utf-8")
    with pytest.raises(b.BuildError, match="missing summary, status"):
        b.build(out=tmp_path / "out", content=content)


def test_chapter_numbers_have_no_gaps(content, tmp_path):
    (content / "02-shop.md").rename(content / "03-shop.md")
    with pytest.raises(b.BuildError, match="no gaps"):
        b.build(out=tmp_path / "out", content=content)


def test_finished_chapters_have_the_full_shape(content, tmp_path):
    """A chapter marked ready needs the In short box and the three closing sections."""
    (content / "02-shop.md").write_text(
        "---\ntitle: Shop\nsummary: One line.\nstatus: ready\n---\n\n## Shop\n",
        encoding="utf-8",
    )
    with pytest.raises(b.BuildError, match="For the three examples"):
        b.build(out=tmp_path / "out", content=content)


def test_finished_chapters_follow_the_shape():
    for p in b.load_pages()[1:]:
        if p.draft:
            continue
        b.render_markdown(p)
        h2 = [h.text for h in p.headings if h.level == 2]
        closing = b.closing_sections(p)
        assert h2[-len(closing) :] == list(closing), f"{p.file}: end with {closing}"


def test_reference_pages_only_need_sources(content, tmp_path):
    """A reference page, such as the glossary, skips the examples and client questions."""
    (content / "02-shop.md").write_text(
        "---\ntitle: Words\nsummary: One line.\nstatus: ready\nkind: reference\n"
        "in_short:\n  - A point.\n---\n\n## Terms\n\nText.\n\n## Sources\n\n- One.\n",
        encoding="utf-8",
    )
    b.build(out=tmp_path / "out", content=content)
    (content / "02-shop.md").write_text(
        "---\ntitle: Words\nsummary: One line.\nstatus: ready\nkind: reference\n"
        "in_short:\n  - A point.\n---\n\n## Terms\n\nText.\n",
        encoding="utf-8",
    )
    with pytest.raises(b.BuildError, match="Sources"):
        b.build(out=tmp_path / "out", content=content)


def test_unknown_kind_is_rejected(content, tmp_path):
    (content / "02-shop.md").write_text(
        "---\ntitle: Shop\nsummary: One line.\nstatus: draft\nkind: poem\n---\n\n## Shop\n",
        encoding="utf-8",
    )
    with pytest.raises(b.BuildError, match="kind must be one of"):
        b.build(out=tmp_path / "out", content=content)
