"""Build the site: Markdown chapters in content/ become a multi-page static site in docs/.

Run it with `python -m blueprint.build`. The output is the same every time for the same input
(no dates or random values), so CI can check that the committed docs/ matches a fresh build.

How it works, in order:
1. Read every chapter in content/. `index.md` is the home page. Chapter files are named
   `NN-slug.md`: NN sets the order, the slug becomes the address (`/slug/`).
2. Turn each chapter's Markdown into HTML. Headings get ids, so they can be linked to.
3. Rewrite links between chapters (`02-modules.md#hybrids`) into page addresses. A link to a
   chapter or heading that doesn't exist stops the build with a clear message.
4. Fill in the page template, then write each page, the search index, the sitemap, a 404 page
   and the assets (CSS, script, fonts) to docs/.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from string import Template

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
ASSETS = HERE / "assets"

SITE_NAME = "Website Blueprint"
SITE_URL = "https://shazmoghaddam.github.io/website-blueprint/"
SITE_PATH = "/website-blueprint/"  # where GitHub Pages serves the site; used by the 404 page
REPO_URL = "https://github.com/ShazMoghaddam/website-blueprint"

REQUIRED_FIELDS = ("title", "summary", "status")
STATUSES = ("draft", "ready")
CHAPTER_FILE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")
MD_LINK = re.compile(r'href="(?:\./)?((?:\d{2}-[a-z0-9-]+|index)\.md)(#[^"]*)?"')


class BuildError(Exception):
    """A problem in the content that has to be fixed before the site can be built."""


@dataclass
class Heading:
    level: int
    id: str
    text: str


@dataclass
class Page:
    file: str  # e.g. "03-design-and-ux.md"
    slug: str  # "" for the home page, else e.g. "design-and-ux"
    number: int | None
    meta: dict
    source: str
    html: str = ""
    headings: list[Heading] = field(default_factory=list)

    @property
    def title(self) -> str:
        return self.meta["title"]

    @property
    def summary(self) -> str:
        return self.meta["summary"]

    @property
    def draft(self) -> bool:
        return self.meta["status"] == "draft"

    @property
    def path(self) -> str:
        """Address relative to the site root: "" or "design-and-ux/"."""
        return f"{self.slug}/" if self.slug else ""

    @property
    def depth(self) -> int:
        return 1 if self.slug else 0


# ---------------------------------------------------------------- reading


def split_front_matter(text: str, file: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise BuildError(f"{file}: must start with a '---' header block")
    try:
        head, body = text[4:].split("\n---\n", 1)
    except ValueError:
        raise BuildError(f"{file}: the header block is never closed with '---'") from None
    try:
        meta = yaml.safe_load(head) or {}
    except yaml.YAMLError as e:
        hint = "put a value in double quotes if it contains a colon"
        raise BuildError(f"{file}: the header isn't valid ({hint})\n{e}") from None
    missing = [k for k in REQUIRED_FIELDS if not meta.get(k)]
    if missing:
        raise BuildError(f"{file}: missing {', '.join(missing)} in the header")
    if meta["status"] not in STATUSES:
        raise BuildError(f"{file}: status must be one of {', '.join(STATUSES)}")
    return meta, body


def load_pages(content: Path = CONTENT) -> list[Page]:
    """The home page first, then the chapters in file-name order."""
    pages: list[Page] = []
    index = content / "index.md"
    if not index.exists():
        raise BuildError("content/index.md (the home page) is missing")
    meta, body = split_front_matter(index.read_text(encoding="utf-8"), "index.md")
    pages.append(Page("index.md", "", None, meta, body))

    for f in sorted(content.glob("*.md")):
        if f.name == "index.md":
            continue
        m = CHAPTER_FILE.match(f.name)
        if not m:
            raise BuildError(f"{f.name}: chapter files are named like 03-design-and-ux.md")
        meta, body = split_front_matter(f.read_text(encoding="utf-8"), f.name)
        pages.append(Page(f.name, m.group(2), int(m.group(1)), meta, body))

    numbers = [p.number for p in pages[1:]]
    if numbers != list(range(1, len(numbers) + 1)):
        raise BuildError(f"chapter numbers must run 01, 02, 03... with no gaps (found {numbers})")
    slugs = [p.slug for p in pages]
    if len(set(slugs)) != len(slugs):
        raise BuildError("two chapters share the same address")
    return pages


# ---------------------------------------------------------------- rendering


def render_markdown(page: Page) -> None:
    md = markdown.Markdown(
        extensions=["tables", "toc", "attr_list", "fenced_code", "sane_lists", "md_in_html"],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )
    page.html = md.convert(page.source)

    def walk(tokens):
        for t in tokens:
            yield Heading(t["level"], t["id"], html.unescape(t["name"]))
            yield from walk(t["children"])

    page.headings = list(walk(md.toc_tokens))
    if re.search(r"<h1[\s>]", page.html):
        raise BuildError(f"{page.file}: use '##' for headings; the page title is the only '#'")


def rewrite_links(page: Page, pages: list[Page]) -> None:
    """Turn links to chapter files into relative page addresses, checking each one exists."""
    by_file = {p.file: p for p in pages}
    prefix = "../" * page.depth

    def swap(m: re.Match) -> str:
        target_file, anchor = m.group(1), m.group(2) or ""
        target = by_file.get(target_file)
        if target is None:
            raise BuildError(f"{page.file}: links to {target_file}, which doesn't exist")
        if anchor and anchor[1:] not in {h.id for h in target.headings}:
            raise BuildError(f"{page.file}: links to {target_file}{anchor}, no such heading")
        if target is page:
            return f'href="{anchor or "./"}"'
        return f'href="{prefix + target.path or "./"}{anchor}"'

    page.html = MD_LINK.sub(swap, page.html)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def nav_html(current: Page, pages: list[Page]) -> str:
    prefix = "../" * current.depth
    items = []
    for p in pages[1:]:
        here = p is current
        attrs = ' aria-current="page"' if here else ""
        state = (
            ' <span class="vh">(being written)</span><span class="dot" aria-hidden="true"></span>'
        )
        link = (
            f'<a href="{prefix}{p.path}"{attrs}><span class="n">{p.number:02d}</span>'
            f'<span class="t">{esc(p.title)}</span>{state if p.draft else ""}</a>'
        )
        sub = ""
        if here:
            subs = [h for h in p.headings if h.level == 2]
            if subs:
                sub = (
                    '<ol class="sub">'
                    + "".join(f'<li><a href="#{h.id}">{esc(h.text)}</a></li>' for h in subs)
                    + "</ol>"
                )
        li = '<li class="here">' if here else "<li>"
        items.append(f"{li}{link}{sub}</li>")
    return "<ol>" + "".join(items) + "</ol>"


def pager_html(page: Page, pages: list[Page]) -> str:
    i = pages.index(page)
    prefix = "../" * page.depth
    parts = []
    if i > 0:
        prev = pages[i - 1]
        label = "Home" if prev.slug == "" else f"{prev.number:02d} · {esc(prev.title)}"
        parts.append(
            f'<a class="prev" href="{prefix}{prev.path or "./"}" rel="prev">'
            f"<span>Previous</span>{label}</a>"
        )
    if i + 1 < len(pages):
        nxt = pages[i + 1]
        parts.append(
            f'<a class="next" href="{prefix}{nxt.path}" rel="next">'
            f"<span>Next</span>{nxt.number:02d} · {esc(nxt.title)}</a>"
        )
    return '<nav class="pager" aria-label="Previous and next">' + "".join(parts) + "</nav>"


def cards_html(pages: list[Page]) -> str:
    cards = []
    for p in pages[1:]:
        badge = '<span class="pill">Being written</span>' if p.draft else ""
        cards.append(
            f'<li><a href="{p.path}"><span class="n">{p.number:02d}</span>'
            f'<strong>{esc(p.title)}</strong><span class="s">{esc(p.summary)}</span>'
            f"{badge}</a></li>"
        )
    return (
        '<section class="chapters-grid" aria-labelledby="chapters-title">'
        '<h2 id="chapters-title">The chapters</h2><ol class="cards">'
        + "".join(cards)
        + "</ol></section>"
    )


def render_page(page: Page, pages: list[Page], template: Template) -> str:
    root = "../" * page.depth
    is_home = page.slug == ""
    if is_home:
        hero = (
            '<header class="hero"><div class="wrap">'
            f'<p class="eyebrow">{esc(page.meta.get("eyebrow", ""))}</p>'
            f"<h1>{esc(page.title)}</h1>"
            f'<p class="lede">{esc(page.meta.get("lede", page.summary))}</p>'
            f'<p class="cta"><a class="button" href="{pages[1].path}">Start reading</a>'
            '<a class="button ghost" href="#chapters-title">See all chapters</a></p>'
            "</div></header>"
        )
        article = (
            f'<div class="prose">{page.html}</div>{cards_html(pages)}{pager_html(page, pages)}'
        )
        title = f"{SITE_NAME}: build websites any business can run"
    else:
        hero = ""
        notice = (
            '<p class="notice"><strong>Being written.</strong> This chapter is an outline '
            "for now. The full chapter is on its way.</p>"
            if page.draft
            else ""
        )
        article = (
            f'<p class="kicker">Chapter {page.number:02d}</p>'
            f"<h1>{esc(page.title)}</h1>"
            f'<p class="summary">{esc(page.summary)}</p>{notice}'
            f'<div class="prose">{page.html}</div>{pager_html(page, pages)}'
        )
        title = f"{page.title} · {SITE_NAME}"

    return template.substitute(
        root=root,
        title=esc(title),
        description=esc(page.summary),
        canonical=SITE_URL + page.path,
        hero=hero,
        nav=nav_html(page, pages),
        article=article,
        repo=REPO_URL,
        body_class="home" if is_home else "chapter",
    )


def search_entries(pages: list[Page]) -> list[dict]:
    """One entry per page section, so a result can jump straight to the right heading."""
    entries = []
    for p in pages:
        chunks = re.split(r"(<h[23] id=\"[^\"]+\">.*?</h[23]>)", p.html)
        heading, anchor = p.title, ""
        for chunk in chunks:
            m = re.match(r"<h[23] id=\"([^\"]+)\">(.*?)</h[23]>", chunk)
            if m:
                anchor, heading = m.group(1), html.unescape(re.sub("<[^>]+>", "", m.group(2)))
                continue
            # List items and paragraphs are kept apart in snippets with a middle dot.
            chunk = re.sub(r"</(li|p|td|th)>", " · ", chunk)
            text = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", chunk))
            text = re.sub(r"( ·)+\s*$", "", re.sub(r"(· )+", "· ", text).strip())
            text = html.unescape(re.sub(r" ([,.;:!?)])", r"\1", text)).strip()
            if text or anchor:
                entries.append(
                    {
                        "page": p.title if p.slug else "Home",
                        "heading": heading,
                        "url": p.path + (f"#{anchor}" if anchor else ""),
                        "text": text,
                    }
                )
        if p.slug:
            entries.append({"page": p.title, "heading": p.title, "url": p.path, "text": p.summary})
    return entries


def sitemap(pages: list[Page]) -> str:
    urls = "".join(f"  <url><loc>{SITE_URL}{p.path}</loc></url>\n" for p in pages)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}</urlset>\n"
    )


def not_found(pages: list[Page], template: Template) -> str:
    """The 404 page can be served at any address, so its links start from the site path."""
    page = Page("404", "", None, {"title": "Page not found", "summary": "", "status": "ready"}, "")
    nav = nav_html(page, pages).replace('href="', f'href="{SITE_PATH}')
    article = (
        '<p class="kicker">404</p><h1>Page not found</h1>'
        '<p class="summary">That page doesn\'t exist, or it has moved. '
        f'Try the search box, or go back to the <a href="{SITE_PATH}">home page</a>.</p>'
    )
    return template.substitute(
        root=SITE_PATH,
        title=esc(f"Page not found · {SITE_NAME}"),
        description="Page not found",
        canonical=SITE_URL,
        hero="",
        nav=nav,
        article=article,
        repo=REPO_URL,
        body_class="chapter",
    )


# ---------------------------------------------------------------- writing


def build(out: Path = OUT, content: Path = CONTENT) -> list[Page]:
    pages = load_pages(content)
    for p in pages:
        render_markdown(p)
    for p in pages:
        rewrite_links(p, pages)

    template = Template((TEMPLATES / "page.html").read_text(encoding="utf-8"))
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for p in pages:
        target = out / p.path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_page(p, pages, template), encoding="utf-8")

    (out / "404.html").write_text(not_found(pages, template), encoding="utf-8")
    (out / "search.json").write_text(
        json.dumps(search_entries(pages), ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    (out / "sitemap.xml").write_text(sitemap(pages), encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n")
    # Tells GitHub Pages to serve the files as they are, without running Jekyll over them.
    (out / ".nojekyll").write_text("")
    shutil.copytree(ASSETS, out / "assets")
    return pages


def main() -> None:
    try:
        pages = build()
    except BuildError as e:
        raise SystemExit(f"Build stopped: {e}") from None
    drafts = sum(p.draft for p in pages)
    print(f"Built {len(pages)} pages ({drafts} still being written) into {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
