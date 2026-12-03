"""The README banner and the GitHub social preview, drawn as SVG.

Both use the site's blueprint-paper look (navy with a fine grid), the three design personalities
from the phone mockups (calm, vibrant and experimental) and, along the bottom, my two-tone
signature split on the diagonal. `assets/build.py` writes them and renders the PNGs.
"""

from __future__ import annotations

NAVY = "#0B1D36"
GRID = "#17345C"
FINE = "#102846"
WHITE = "#F4F6FA"
SUB = "#A9B6CC"
ACCENT = "#FF9A62"
# The two-tone signature, in this site's footer colours (light mode): violet and tangerine.
SIG_A, SIG_B = "#5B2BFF", "#FF6B35"

SANS = "Inter, system-ui, sans-serif"
MONO = "JetBrains Mono, DejaVu Sans Mono, ui-monospace, monospace"
SERIF = "Georgia, Times New Roman, serif"
DISPLAY = "Playfair Display, Georgia, serif"  # the site's italic display serif

KICKER = "DESIGN · BUILD · SELL · LOOK AFTER"
TAGLINE = "Modern websites for any business, big or small"
FACTS = "11 CHAPTERS · 20 CHARTS · 9 DIAGRAMS · 3 EXAMPLE BUSINESSES"


def grid(w: int, h: int) -> str:
    """Blueprint paper: a fine 16px grid under a bolder 64px one."""
    lines = []
    for step, colour in ((16, FINE), (64, GRID)):
        for x in range(0, w, step):
            lines.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{colour}"/>')
        for y in range(0, h, step):
            lines.append(f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{colour}"/>')
    return f'<rect width="{w}" height="{h}" fill="{NAVY}"/>' + "".join(lines)


def signature(w: int, h: int, band: int) -> str:
    """The two-tone band along the bottom, split on a slant like my site's footer."""
    y, mid, lean = h - band, w * 0.56, band * 2
    return (
        f'<rect x="0" y="{y}" width="{w}" height="{band}" fill="{SIG_B}"/>'
        f'<polygon points="0,{y} {mid + lean},{y} {mid},{h} 0,{h}" fill="{SIG_A}"/>'
    )


def phone(x: float, y: float, w: float, style: str) -> str:
    """A small phone in one of the three design personalities from chapter 03."""
    h = w * 2.05
    r = w * 0.16
    s = [f'<g transform="translate({x:.1f} {y:.1f})">']
    s.append(f'<rect width="{w:.1f}" height="{h:.1f}" rx="{r:.1f}" fill="#0B0B0F"/>')
    sx, sy, sw, sh, sr = w * 0.04, w * 0.04, w * 0.92, h - w * 0.08, r * 0.8
    clip = f"clip-{style}-{int(x)}"
    s.append(
        f'<clipPath id="{clip}"><rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" '
        f'height="{sh:.1f}" rx="{sr:.1f}"/></clipPath><g clip-path="url(#{clip})">'
    )
    u = w / 100  # one unit is 1% of the phone's width

    def box(bx, by, bw, bh, fill, rx=3.0, extra=""):
        return (
            f'<rect x="{bx * u:.1f}" y="{by * u:.1f}" width="{bw * u:.1f}" height="{bh * u:.1f}" '
            f'rx="{rx * u:.1f}" fill="{fill}"{extra}/>'
        )

    if style == "calm":  # Fernbrook Primary School: warm neutrals with one tangerine pop
        s.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#F5F3EF"/>')
        s.append(f'<circle cx="{18 * u:.1f}" cy="{22 * u:.1f}" r="{7 * u:.1f}" fill="#FF5B2E"/>')
        s.append(box(30, 18, 40, 4, "#1D1D1F", 2))
        s.append(box(30, 25, 26, 3, "#B8B2A8", 1.5))
        s.append(box(10, 38, 80, 16, "#FFFFFF", 6, ' stroke="#E6E2DA"'))
        s.append(f'<circle cx="{19 * u:.1f}" cy="{46 * u:.1f}" r="{2.6 * u:.1f}" fill="#FF5B2E"/>')
        s.append(box(26, 43, 52, 3.4, "#1D1D1F", 1.7))
        s.append(box(26, 49, 36, 2.6, "#B8B2A8", 1.3))
        for i, (tx, ty) in enumerate(((10, 60), (52, 60), (10, 100), (52, 100))):
            s.append(box(tx, ty, 38, 34, "#FFFFFF", 7, ' stroke="#E6E2DA"'))
            s.append(box(tx + 6, ty + 6, 10, 10, "#FF5B2E" if i == 0 else "#1D1D1F", 3))
            s.append(box(tx + 6, ty + 22, 22, 3.4, "#1D1D1F", 1.7))
        s.append(box(10, 142, 80, 30, "#FFFFFF", 7, ' stroke="#E6E2DA"'))
        s.append(box(16, 150, 46, 3.4, "#1D1D1F", 1.7))
        s.append(box(16, 158, 60, 2.6, "#B8B2A8", 1.3))
        s.append(box(16, 164, 40, 2.6, "#B8B2A8", 1.3))
    elif style == "vibrant":  # Larchmere Homes: electric violet, lime and coral
        s.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#FFFFFF"/>')
        s.append(box(0, 0, 100, 70, "#5B2BFF", 14))
        s.append(box(10, 16, 34, 4, "#FFFFFF", 2))
        s.append(box(10, 28, 70, 7, "#FFFFFF", 3))
        s.append(box(10, 38, 52, 7, "#FFFFFF", 3))
        s.append(box(10, 52, 44, 10, "#C8F53B", 5))
        s.append(box(10, 78, 80, 46, "#F4F1FF", 8))
        s.append(box(14, 82, 72, 26, "#2FA084", 6))
        s.append(box(14, 82, 30, 26, "#FF6500", 6))
        s.append(box(14, 112, 44, 3.4, "#14102B", 1.7))
        s.append(f'<circle cx="{80 * u:.1f}" cy="{116 * u:.1f}" r="{4 * u:.1f}" fill="#FF4D6D"/>')
        s.append(box(10, 132, 38, 40, "#F4F1FF", 8))
        s.append(box(52, 132, 38, 40, "#F4F1FF", 8))
        s.append(box(15, 138, 12, 12, "#2845D6", 3))
        s.append(box(57, 138, 12, 12, "#FF4B91", 3))
        s.append(box(15, 158, 26, 3.4, "#14102B", 1.7))
        s.append(box(57, 158, 26, 3.4, "#14102B", 1.7))
    else:  # Still Room Yoga: a dusk gradient, oversized italic type and a breathing orb
        gid = f"dusk-{int(x)}"
        s.append(
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0.35" y2="1">'
            '<stop offset="0" stop-color="#FFD9C2"/><stop offset=".45" stop-color="#F7C6D4"/>'
            '<stop offset="1" stop-color="#C9B8FF"/></linearGradient></defs>'
        )
        s.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#{gid})"/>')
        s.append(
            f'<text x="{10 * u:.1f}" y="{30 * u:.1f}" font-family="{SERIF}" '
            f'font-size="{15 * u:.1f}" fill="#22152E">Still Room</text>'
        )
        s.append(
            f'<text x="{9 * u:.1f}" y="{78 * u:.1f}" font-family="{SERIF}" font-style="italic" '
            f'font-size="{23 * u:.1f}" fill="#22152E">Breathe.</text>'
        )
        for rad, op in ((30, 0.18), (22, 0.3), (14, 0.55)):
            s.append(
                f'<circle cx="{50 * u:.1f}" cy="{122 * u:.1f}" r="{rad * u:.1f}" fill="#7B3FE4" '
                f'fill-opacity="{op}"/>'
            )
        s.append(box(10, 166, 80, 14, "#22152E", 7))
        s.append(box(32, 171.5, 36, 3.2, "#FFF4EC", 1.6))
    s.append("</g>")
    # The camera notch, drawn over the screen.
    s.append(box(36, 7, 28, 5, "#0B0B0F", 2.5))
    s.append("</g>")
    return "".join(s)


def text(x, y, value, size, fill, family=SANS, weight=400, spacing=0.0) -> str:
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'letter-spacing="{spacing}" fill="{fill}">{value}</text>'
    )


def flair(word: str) -> str:
    """A word in the italic display serif and the accent colour, as on the site's titles."""
    return (
        f'<tspan font-family="{DISPLAY}" font-style="italic" font-weight="700" '
        f'letter-spacing="0" fill="{ACCENT}">{word}</tspan>'
    )


def svg(w: int, h: int, label: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n'
    )


LABEL = (
    "Website Blueprint: modern websites for any business, big or small. "
    "11 chapters, with three example phone screens in calm, vibrant and experimental styles."
)


def banner() -> str:
    """The README banner, 1280 by 400."""
    w, h = 1280, 400
    body = [grid(w, h)]
    body.append(text(64, 92, KICKER, 14, ACCENT, MONO, 500, 3))
    body.append(text(60, 178, f"Website {flair('Blueprint')}", 76, WHITE, SANS, 800, -1.5))
    body.append(text(64, 226, TAGLINE, 24, SUB))
    body.append(text(64, 300, FACTS, 13, SUB, MONO, 400, 2.2))
    body.append(phone(800, 70, 140, "calm"))
    body.append(phone(960, 40, 140, "experimental"))
    body.append(phone(1120, 70, 140, "vibrant"))
    body.append(signature(w, h, 14))
    return svg(w, h, LABEL, "".join(body))


def social_preview() -> str:
    """GitHub's social preview, 1280 by 640."""
    w, h = 1280, 640
    body = [grid(w, h)]
    body.append(text(72, 210, KICKER, 16, ACCENT, MONO, 500, 3.2))
    body.append(text(66, 300, "Website", 92, WHITE, SANS, 800, -2))
    body.append(text(66, 396, flair("Blueprint"), 96, WHITE, SANS, 800, -2))
    body.append(text(72, 452, TAGLINE, 26, SUB))
    body.append(text(72, 520, "by Shaz Moghaddam · London", 15, SUB, MONO, 400, 2))
    body.append(phone(720, 150, 160, "calm"))
    body.append(phone(900, 100, 160, "experimental"))
    body.append(phone(1080, 150, 160, "vibrant"))
    body.append(signature(w, h, 18))
    return svg(w, h, LABEL, "".join(body))
