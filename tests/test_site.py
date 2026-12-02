"""The built site: it matches the committed docs/, every internal link works, and the basics of
accessibility are in place on every page."""

import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest

from blueprint import build as b

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def site(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("site")
    b.build(out=out)
    return out


class Scan(HTMLParser):
    """Collects what the checks need from one page."""

    def __init__(self):
        super().__init__()
        self.ids, self.links, self.h1, self.imgs_without_alt = [], [], 0, 0
        self.lang, self.title, self._in_title, self.has_main = None, "", False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "img" and not a.get("alt") and a.get("alt") != "":
            self.imgs_without_alt += 1
        if tag == "main" and a.get("id") == "content":
            self.has_main = True
        if tag == "title":
            self._in_title = True
        for key in ("href", "src"):
            if a.get(key) is not None:
                self.links.append(a[key])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def scan(path: Path) -> Scan:
    s = Scan()
    s.feed(path.read_text(encoding="utf-8"))
    return s


def pages(site: Path):
    return sorted(site.rglob("*.html"))


def resolve(site: Path, page: Path, href: str) -> tuple[Path, str] | None:
    """Where an internal link points: (file, anchor). None for external links."""
    parts = urlsplit(href)
    if parts.scheme or href.startswith("//"):
        return None
    if parts.path.startswith(b.SITE_PATH):
        target = site / unquote(parts.path[len(b.SITE_PATH) :])
    elif parts.path:
        target = (page.parent / unquote(parts.path)).resolve()
    else:
        target = page
    if target.is_dir() or parts.path.endswith("/"):
        target = target / "index.html"
    return target, parts.fragment


def test_docs_matches_a_fresh_build(site):
    """The committed docs/ must be rebuilt and committed with every content change."""
    docs = ROOT / "docs"
    built = {p.relative_to(site) for p in site.rglob("*") if p.is_file()}
    committed = {p.relative_to(docs) for p in docs.rglob("*") if p.is_file()}
    assert built == committed, "docs/ is out of date: run `python -m blueprint.build`"
    stale = [str(p) for p in built if (site / p).read_bytes() != (docs / p).read_bytes()]
    assert not stale, f"docs/ is out of date ({', '.join(stale)}): run `python -m blueprint.build`"


def test_every_internal_link_and_anchor_works(site):
    ids = {p.resolve(): set(scan(p).ids) for p in pages(site)}
    broken = []
    for page in pages(site):
        for href in scan(page).links:
            hit = resolve(site, page, href)
            if hit is None:
                continue
            target, anchor = hit
            target = target.resolve()
            if not target.exists():
                broken.append(f"{page.relative_to(site)} -> {href} (no such file)")
            elif anchor and target.suffix == ".html" and anchor not in ids.get(target, set()):
                broken.append(f"{page.relative_to(site)} -> {href} (no such heading)")
    assert not broken, "Broken links:\n" + "\n".join(broken)


def test_search_results_all_point_somewhere(site):
    entries = json.loads((site / "search.json").read_text(encoding="utf-8"))
    assert entries
    index = site / "index.html"
    for e in entries:
        assert {"page", "heading", "url", "text"} <= e.keys()
        target, anchor = resolve(site, index, e["url"] or "./")
        assert target.exists(), e["url"]
        if anchor:
            assert anchor in scan(target).ids, e["url"]


@pytest.mark.parametrize("name", ["index.html", "404.html", "the-common-base/index.html"])
def test_key_pages_exist(site, name):
    assert (site / name).exists()


def test_accessibility_basics(site):
    problems = []
    for page in pages(site):
        s, name = scan(page), page.relative_to(site)
        if s.lang != "en-GB":
            problems.append(f"{name}: page language should be en-GB")
        if s.h1 != 1:
            problems.append(f"{name}: needs exactly one main heading (h1), found {s.h1}")
        if s.imgs_without_alt:
            problems.append(f"{name}: {s.imgs_without_alt} image(s) without alt text")
        if not s.has_main:
            problems.append(f'{name}: no <main id="content"> for the skip link')
        if not s.title.strip():
            problems.append(f"{name}: empty <title>")
        dupes = {i for i in s.ids if s.ids.count(i) > 1}
        if dupes:
            problems.append(f"{name}: repeated ids {sorted(dupes)}")
    assert not problems, "\n".join(problems)


def test_sitemap_lists_every_page(site):
    sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
    for p in b.load_pages():
        assert f"<loc>{b.SITE_URL}{p.path}</loc>" in sitemap
