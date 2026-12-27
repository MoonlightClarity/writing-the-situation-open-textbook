"""Figure library for the interactive textbook.

Every figure is generated programmatically and measured with real TrueType font
metrics (Pillow / ImageFont), so labels are wrapped and boxes are sized to fit
their text. Element ids are namespaced per asset, so inlining many figures in
one HTML document can never collide.
"""

from __future__ import annotations

import os
from PIL import ImageFont

FONT_REG = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "arial.ttf")
FONT_BOLD = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "arialbd.ttf")

INK = "#1f2933"
MUTED = "#52606d"
PAPER = "#ffffff"
ACCENT = "#1f5f8b"
ACCENT2 = "#a33a3a"
SOFT = "#e8eef4"
SOFT2 = "#f3ece2"
FONT_STACK = "Arial, Helvetica, sans-serif"

_font_cache: dict = {}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    key = (size, bold)
    if key not in _font_cache:
        path = FONT_BOLD if bold else FONT_REG
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def text_width(text: str, size: int, bold: bool = False) -> float:
    """Advance width of a string in pixels, measured with the real font."""
    return font(size, bold).getlength(text)


def wrap(text: str, size: int, max_w: float, bold: bool = False) -> list:
    """Greedy word wrap using measured widths. Never exceeds max_w."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = word if not current else current + " " + word
        if text_width(candidate, size, bold) <= max_w or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def svg_open(w: int, h: int, ns: str, title: str, desc: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
        'role="img" aria-labelledby="%s-title %s-desc" class="figure-svg">' % (w, h, w, h, ns, ns)
        + '<title id="%s-title">%s</title><desc id="%s-desc">%s</desc>' % (ns, title, ns, desc)
        + "<defs>"
        + '<marker id="%s-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>'
        % (ns, ACCENT)
        + '<marker id="%s-arrow2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>'
        % (ns, ACCENT2)
        + "</defs>"
    )


def rect(x, y, w, h, ns, name, fill=SOFT, stroke=ACCENT, rx=10, sw=2) -> str:
    return '<rect id="%s-%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%d" fill="%s" stroke="%s" stroke-width="%d"/>' % (
        ns, name, x, y, w, h, rx, fill, stroke, sw)


def circle(cx, cy, r, ns, name, fill=SOFT, stroke=ACCENT, sw=2) -> str:
    return '<circle id="%s-%s" cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="%s" stroke-width="%d"/>' % (
        ns, name, cx, cy, r, fill, stroke, sw)


def text_block(x, y, w, lines, ns, size=15, bold=False, color=INK, anchor="middle", line_h=None, tight=False) -> str:
    """Emit one <text> per wrapped line, each tagged with the box it must fit inside.

    tight=False (default): the box is the container the text must fit inside.
    tight=True: the box is measured to the line itself, for free-floating labels.
    """
    if isinstance(lines, str):
        lines = [lines]
    lh = line_h or size * 1.35
    out = []
    for i, line in enumerate(lines):
        ty = y + i * lh
        if tight:
            width = text_width(line, size, bold)
            if anchor == "middle":
                bx = x - width / 2
            elif anchor == "end":
                bx = x - width
            else:
                bx = x
            box = (bx, ty - size, width + 2, size * 1.35)
        else:
            bx = x - w / 2 if anchor == "middle" else x
            box = (bx, y - lh, w, lh * len(lines))
        out.append(
            '<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" font-weight="%s" fill="%s" '
            'text-anchor="%s" data-box="%.1f,%.1f,%.1f,%.1f" data-font="%s" data-size="%d" data-bold="%s">%s</text>'
            % (
                x, ty, FONT_STACK, size, "bold" if bold else "normal", color, anchor,
                box[0], box[1], box[2], box[3],
                "arialbd.ttf" if bold else "arial.ttf", size, "1" if bold else "0",
                escape(line),
            )
        )
    return "".join(out)


def label(x, y, text, ns, size=13, bold=False, color=MUTED, anchor="start") -> str:
    return (
        '<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" font-weight="%s" fill="%s" '
        'text-anchor="%s" data-box="%.1f,%.1f,%.1f,%.1f" data-font="%s" data-size="%d" data-bold="%s">%s</text>'
        % (
            x, y, FONT_STACK, size, "bold" if bold else "normal", color, anchor,
            (x - text_width(text, size, bold) / 2) if anchor == "middle" else
            (x - text_width(text, size, bold)) if anchor == "end" else x,
            y - size, text_width(text, size, bold) + 2, size * 1.35,
            "arialbd.ttf" if bold else "arial.ttf", size, "1" if bold else "0",
            escape(text),
        )
    )


def line(x1, y1, x2, y2, ns, name, color=ACCENT, sw=2, arrow=False, dashed=False) -> str:
    marker = ' marker-end="url(#%s-arrow)"' % ns if arrow else ""
    dash = ' stroke-dasharray="7 6"' if dashed else ""
    return '<line id="%s-%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%d"%s%s/>' % (
        ns, name, x1, y1, x2, y2, color, sw, marker, dash)


def poly(points, ns, name, color=ACCENT, sw=2, arrow=False, dashed=False) -> str:
    marker = ' marker-end="url(#%s-arrow)"' % ns if arrow else ""
    dash = ' stroke-dasharray="7 6"' if dashed else ""
    pts = " ".join("%.1f,%.1f" % (p[0], p[1]) for p in points)
    return '<polyline id="%s-%s" points="%s" fill="none" stroke="%s" stroke-width="%d"%s%s/>' % (
        ns, name, pts, color, sw, marker, dash)


def escape(s: str) -> str:
    return (
        s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    )


def node(x, y, w, h, ns, name, text, fill=SOFT, stroke=ACCENT, size=15, bold=True, sub=None) -> str:
    """A measured box with wrapped, fitted text."""
    inner = w - 24
    lines = wrap(text, size, inner, bold)
    if sub:
        lines += wrap(sub, size - 3, inner, False)
    total_h = len(lines) * (size * 1.32) + 16
    top = y + (h - total_h) / 2
    return rect(x, y, w, h, ns, name, fill=fill, stroke=stroke) + text_block(
        x + w / 2, top + size * 1.05, inner, lines, ns, size=size, bold=bold
    )


def svg_close() -> str:
    return "</svg>"
