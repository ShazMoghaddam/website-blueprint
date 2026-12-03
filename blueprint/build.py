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

from blueprint import branding
from blueprint.knok import knok

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
ASSETS = HERE / "assets"
DIAGRAMS = ROOT / "diagrams"
CHARTS = ROOT / "charts"
MOCKUPS = ROOT / "mockups"
# Bezel tiles (clock and calendar) run live inside some mockups. The script is served from this site
# and only loaded on pages that use a tile.
BEZEL_TILES = "assets/vendor/bezel-tiles-2.3.0.min.js"
# Orbs (dot animations) also run in some mockups, loaded the same way: only where a page uses one.
ORBS = "assets/vendor/orbs-1.8.0.min.js"

SITE_NAME = "Website Blueprint"
SITE_URL = "https://shazmoghaddam.github.io/website-blueprint/"
SITE_PATH = "/website-blueprint/"  # where GitHub Pages serves the site; used by the 404 page
REPO_URL = "https://github.com/ShazMoghaddam/website-blueprint"

REQUIRED_FIELDS = ("title", "summary", "status")
# Every finished chapter has the same shape, so readers always know where to look.
READY_SECTIONS = ("For the three examples", "Questions to ask the client", "Sources")
# A reference page, such as the glossary, has no examples or client questions: it ends with Sources.
REFERENCE_SECTIONS = ("Sources",)
KINDS = ("chapter", "reference")
FIGURE = re.compile(r"^\{% (diagram|chart|mockups) ([a-z0-9-]+(?: [a-z0-9-]+)*) %\}$", re.M)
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
    box_html: str = ""  # the In short box, if the chapter has one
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
        hint = "put a value in double quotes if it contains a colon or starts with ** or a quote"
        raise BuildError(f"{file}: the header isn't valid ({hint})\n{e}") from None
    missing = [k for k in REQUIRED_FIELDS if not meta.get(k)]
    if missing:
        raise BuildError(f"{file}: missing {', '.join(missing)} in the header")
    if meta["status"] not in STATUSES:
        raise BuildError(f"{file}: status must be one of {', '.join(STATUSES)}")
    if meta.get("kind", "chapter") not in KINDS:
        raise BuildError(f"{file}: kind must be one of {', '.join(KINDS)}")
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
        extensions=[
            "tables",
            "toc",
            "attr_list",
            "def_list",
            "fenced_code",
            "sane_lists",
            "md_in_html",
        ],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )
    figures: list[tuple[str, str]] = []

    def hold(m: re.Match) -> str:
        figures.append((m.group(1), m.group(2)))
        return f"FIGURE{len(figures) - 1}END"

    page.html = md.convert(FIGURE.sub(hold, page.source))
    for i, (kind, name) in enumerate(figures):
        if kind == "diagram":
            html_ = diagram_html(name, page.file)
        elif kind == "chart":
            html_ = chart_html(name, page.file)
        else:
            html_ = mockups_html(name.split(), page.file, "../" * page.depth)
        page.html = page.html.replace(f"<p>FIGURE{i}END</p>", html_)
        if f"FIGURE{i}END" in page.html:
            raise BuildError(f"{page.file}: put {{% {kind} {name} %}} on a line of its own")

    def walk(tokens):
        for t in tokens:
            yield Heading(t["level"], t["id"], html.unescape(t["name"]))
            yield from walk(t["children"])

    page.headings = list(walk(md.toc_tokens))
    if re.search(r"<h1[\s>]", page.html):
        raise BuildError(f"{page.file}: use '##' for headings; the page title is the only '#'")
    in_short = page.meta.get("in_short") or []
    if in_short:
        page.box_html = (
            '<aside class="in-short" aria-label="In short"><p class="label">In short</p><ul>'
            + "".join(f"<li>{inline_md(item)}</li>" for item in in_short)
            + "</ul></aside>"
        )
    if page.slug and not page.draft:
        names = {h.text for h in page.headings if h.level == 2}
        missing = [s for s in closing_sections(page) if s not in names]
        if missing:
            raise BuildError(f"{page.file}: a finished chapter needs '## {missing[0]}'")
        if not page.meta.get("in_short"):
            raise BuildError(f"{page.file}: a finished chapter needs in_short in its header")


# ---------------------------------------------------------------- figures


def closing_sections(page: Page) -> tuple[str, ...]:
    """The sections a finished page must end with, by its kind."""
    return REFERENCE_SECTIONS if page.meta.get("kind") == "reference" else READY_SECTIONS


def diagram_html(name: str, file: str) -> str:
    """A hand-drawn diagram, placed in the page so it follows the light or dark theme."""
    path = DIAGRAMS / f"{name}.svg"
    if not path.exists():
        raise BuildError(f"{file}: no diagram called {name} (looked for diagrams/{name}.svg)")
    svg = path.read_text(encoding="utf-8").strip()
    title = re.search(r"<title[^>]*>(.*?)</title>", svg, re.S)
    if not title or "<desc" not in svg:
        raise BuildError(f"diagrams/{name}.svg needs a <title> and a <desc> for screen readers")
    return (
        f'<figure class="figure diagram" id="figure-{name}"><div class="scroll">{svg}</div>'
        f"<figcaption>{title.group(1)}</figcaption></figure>"
    )


MOCK_CHART = re.compile(r"\{\{chart:([a-z0-9-]+)\}\}")


def mock_chart_html(name: str, file: str) -> str:
    """A Bezel Charts chart inside a mockup, in both themes. The mockup describes it in words."""
    drawings = []
    for theme in ("light", "dark"):
        path = CHARTS / f"mock-{name}-{theme}.svg"
        if not path.exists():
            raise BuildError(f"{file}: no mockup chart called {name} (in MOCK_CHARTS?)")
        drawings.append(
            f'<span class="theme-{theme}">{path.read_text(encoding="utf-8").strip()}</span>'
        )
    return f'<span class="m-chart">{"".join(drawings)}</span>'


def mockups_html(names: list[str], file: str, root: str) -> str:
    """Phone mockups side by side, numbered, with each one's caption listed underneath.

    A mockup writes `{{root}}` before site paths (such as its photos), and gets the right
    relative path for the page it's placed on.
    """
    phones, captions = [], []
    for name in names:
        path = MOCKUPS / f"{name}.html"
        if not path.exists():
            raise BuildError(f"{file}: no mockup called {name} (looked for mockups/{name}.html)")
        mock = path.read_text(encoding="utf-8").strip().replace("{{root}}", root)
        mock = MOCK_CHART.sub(lambda m: mock_chart_html(m.group(1), file), mock)
        caption = re.search(r'data-caption="([^"]+)"', mock)
        if not caption or 'role="img"' not in mock or "aria-label=" not in mock:
            raise BuildError(f"mockups/{name}.html needs role, aria-label and data-caption")
        phones.append(f'<div class="phone">{mock}</div>')
        captions.append(f"<li>{caption.group(1)}</li>")
    return (
        f'<figure class="mockups" id="figure-{names[0]}"><div class="row">{"".join(phones)}</div>'
        f"<figcaption>Example screens, left to right. The businesses are fictional."
        f"<ol>{''.join(captions)}</ol></figcaption></figure>"
    )


def chart_html(name: str, file: str) -> str:
    """A Bezel Charts chart in both themes, with its caption, source and data."""
    meta_path = CHARTS / f"{name}.json"
    if not meta_path.exists():
        raise BuildError(
            f"{file}: no chart called {name} (run `python -m blueprint.charts` first?)"
        )
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    for key in ("caption", "source", "alt", "table"):
        if not meta.get(key):
            raise BuildError(f"charts/{name}.json has no {key}")
    drawings = "".join(
        f'<div class="theme-{t}">{(CHARTS / f"{name}-{t}.svg").read_text(encoding="utf-8").strip()}'
        "</div>"
        for t in ("light", "dark")
    )
    table = meta["table"]
    head = "".join(f'<th scope="col">{esc(c)}</th>' for c in table["columns"])
    body = "".join(
        f'<tr><th scope="row">{esc(r[0])}</th>'
        + "".join(f"<td>{esc(v)}</td>" for v in r[1:])
        + "</tr>"
        for r in table["rows"]
    )
    return (
        f'<figure class="figure chart" id="figure-{name}">'
        f'<div class="scroll" style="--w: {meta["width"]}px">{drawings}</div>'
        f'<figcaption>{esc(meta["caption"])} <span class="source">Source: '
        f"{esc(meta['source'])}</span></figcaption>"
        f'<details class="data"><summary>Show the data</summary><div class="scroll"><table>'
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div></details></figure>"
    )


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
    page.box_html = MD_LINK.sub(swap, page.box_html)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def flair(title: str) -> str:
    """The title with its last word set in the italic display serif, for a bit of contrast."""
    words = esc(title).split(" ")
    if len(words) < 2:
        return f'<em class="flair">{words[0]}</em>'
    return " ".join(words[:-1]) + f' <em class="flair">{words[-1]}</em>'


def hue(page: Page) -> str:
    """Each chapter has its own colour, hue-1 to hue-11 in site.css."""
    return f"hue-{page.number}"


def inline_md(text: str) -> str:
    """Markdown for one line of the header, such as an In short point: bold, code and links."""
    out = markdown.markdown(str(text))
    return re.sub(r"^<p>(.*)</p>$", r"\1", out, flags=re.S)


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
        li = f'<li class="{hue(p)} here">' if here else f'<li class="{hue(p)}">'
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
            f'<li class="{hue(p)}"><a href="{p.path}">'
            f'<span class="art">{knok(f"{p.number:02d}")}'
            f'<span class="vh">Chapter {p.number}</span></span>'
            f'<strong>{esc(p.title)}</strong><span class="s">{esc(p.summary)}</span>'
            f"{badge}</a></li>"
        )
    return (
        '<section class="chapters-grid" aria-labelledby="chapters-title">'
        '<h2 id="chapters-title">The chapters</h2><ol class="cards">'
        + "".join(cards)
        + "</ol></section>"
    )


def hero_phones() -> str:
    """The three example phones from the banner, one per design personality."""
    phones = branding.phone(0, 30, 150, "calm")
    phones += branding.phone(170, 0, 150, "experimental")
    phones += branding.phone(340, 30, 150, "vibrant")
    return f'<svg viewBox="0 0 490 340" focusable="false">{phones}</svg>'


def render_page(page: Page, pages: list[Page], template: Template) -> str:
    root = "../" * page.depth
    is_home = page.slug == ""
    if is_home:
        hero = (
            '<header class="hero"><div class="wrap">'
            f'<p class="eyebrow">{esc(page.meta.get("eyebrow", ""))}</p>'
            f"<h1>{flair(page.title)}</h1>"
            f'<p class="lede">{esc(page.meta.get("lede", page.summary))}</p>'
            f'<p class="cta"><a class="button" href="{pages[1].path}">Start reading</a>'
            '<a class="button ghost" href="#chapters-title">See all chapters</a></p>'
            f'<div class="hero-art" aria-hidden="true">{hero_phones()}</div>'
            "</div>"
            '<ol class="spectrum" aria-hidden="true">'
            + "".join(f'<li class="{hue(p)}"></li>' for p in pages[1:])
            + "</ol></header>"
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
        box = page.box_html
        article = (
            f'<p class="kicker"><span>Chapter</span>{knok(f"{page.number:02d}")}'
            f'<span class="vh">{page.number}</span></p>'
            f"<h1>{flair(page.title)}</h1>"
            f'<p class="summary">{esc(page.summary)}</p>{notice}{box}'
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
        body_class="home" if is_home else f"chapter {hue(page)}",
        scripts=page_scripts(page.html, root),
    )


def page_scripts(page_html: str, root: str) -> str:
    """Load the Bezel tiles and Orbs scripts only on pages that use them."""
    tags = []
    if "<bezel-" in page_html:
        tags.append(f'<script type="module" src="{root}{BEZEL_TILES}"></script>')
    if "data-orb" in page_html:
        tags.append(f'<script src="{root}{ORBS}" defer></script>')
    return "\n".join(tags)


def search_entries(pages: list[Page]) -> list[dict]:
    """One entry per page section, so a result can jump straight to the right heading."""
    entries = []
    for p in pages:
        # Figures aren't searchable text: drop the drawings, data tables and mockups.
        figures = (
            r"<svg.*?</svg>|<details class=\"data\">.*?</details>"
            r"|<figure class=\"mockups\".*?</figure>"
        )
        text_html = re.sub(figures, " ", p.html, flags=re.S)
        chunks = re.split(r"(<h[23] id=\"[^\"]+\">.*?</h[23]>)", text_html)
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
        scripts="",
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
    if (MOCKUPS / "photos").exists():
        shutil.copytree(MOCKUPS / "photos", out / "assets" / "photos")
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
