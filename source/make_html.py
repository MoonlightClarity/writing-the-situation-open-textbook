"""Builds the standalone HTML5 textbook from the Markdown source.

Run:  python source/make_html.py
Outputs: <Book Title>.html and index.html (byte-identical) in the project root,
         plus LMS rubric CSVs in lms/.
"""

from __future__ import annotations

import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT = os.path.join(HERE, "content")
WIDGETS = os.path.join(HERE, "widgets")
FIGURES = os.path.join(HERE, "figures")
BUILD = os.path.join(HERE, "build")

BOOK_TITLE = "Writing the Situation"
BOOK_SUBTITLE = "An Interactive English Composition I Textbook"
BOOK_ID = "writing-the-situation-1"


class Ctx:
    def __init__(self):
        self.ids = set()
        self.search = []
        self.widget_seq = 0
        self.missing_widgets = []
        self.missing_figures = []

    def unique(self, base):
        cand = base
        n = 2
        while cand in self.ids:
            cand = "%s-%d" % (base, n)
            n += 1
        self.ids.add(cand)
        return cand


def slugify(text):
    text = re.sub(r"\[([^\]]*)\]\([^\)]*\)", r"\1", text)
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-{2,}", "-", text)
    return text.strip("-") or "section"


def inline(text):
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", out)

    def link(m):
        label, url = m.group(1), m.group(2)
        if url.startswith("#"):
            return '<a class="xref" href="%s">%s</a>' % (url, label)
        return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (url, label)

    out = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, out)
    return out


def split_row(line):
    cells = line.strip().strip("|").split("|")
    return [c.strip() for c in cells]


def parse_lists(lines, i, indent=0):
    """Parse a list block starting at lines[i]; returns (html, next_index)."""
    items = []
    pattern = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
    while i < len(lines):
        line = lines[i]
        m = pattern.match(line)
        if not m:
            if line.strip() == "" and i + 1 < len(lines) and pattern.match(lines[i + 1]) and len(pattern.match(lines[i + 1]).group(1)) >= indent:
                i += 1
                continue
            break
        cur_indent = len(m.group(1))
        if cur_indent < indent:
            break
        if cur_indent > indent:
            sub_html, i = parse_lists(lines, i, cur_indent)
            if items:
                items[-1] = items[-1] + [sub_html]
            continue
        marker = m.group(2)
        text = m.group(3)
        i += 1
        while i < len(lines) and lines[i].strip() and not pattern.match(lines[i]) and not lines[i].strip().startswith(("|", "#", ":::")):
            text += " " + lines[i].strip()
            i += 1
        items.append([inline(text)])
    tag = "ul" if not items or not re.match(r"^\d", lines[0].strip().split()[0]) else "ol"
    if items:
        first_marker = None
        for ln in lines:
            m = pattern.match(ln)
            if m:
                first_marker = m.group(2)
                break
        tag = "ol" if re.match(r"^\d", first_marker or "") else "ul"
    parts = []
    for it in items:
        body = it[0]
        for extra in it[1:]:
            body += extra
        parts.append("<li>%s</li>" % body)
    return "<%s>%s</%s>" % (tag, "".join(parts), tag), i


def md_to_html(text, ctx, section_title):
    lines = text.split("\n")
    out = []
    i = 0
    n = len(lines)
    first_heading = True
    while i < n:
        raw = lines[i]
        stripped = raw.strip()
        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>%s</code></pre>" % html.escape("\n".join(buf), quote=False))
            continue

        if stripped.startswith(":::"):
            parts = stripped.split()
            kind = parts[1] if len(parts) > 1 else ""
            args = parts[2:]
            body_lines = []
            j = i + 1
            if kind != "hr":
                while j < n and lines[j].strip() != ":::":
                    body_lines.append(lines[j])
                    j += 1
            i = j + 1 if kind != "hr" else i + 1
            body = "\n".join(body_lines).strip()
            if kind == "figure":
                slug = args[0] if args else ""
                path = os.path.join(FIGURES, slug + ".svg")
                if os.path.exists(path):
                    with open(path, "r", encoding="utf-8") as fh:
                        svg = fh.read().strip()
                    cap = body
                    out.append(
                        '<figure id="fig-%s"><div class="figure-holder">%s</div><figcaption>%s</figcaption></figure>'
                        % (slug, svg, inline(cap) if cap else "")
                    )
                else:
                    ctx.missing_figures.append(slug)
                    out.append('<p class="wb-missing">Figure not found: %s</p>' % slug)
            elif kind == "widget":
                slug = args[0] if args else ""
                ctx.widget_seq += 1
                wid = "wb-%s-%d" % (slug, ctx.widget_seq)
                ctx.ids.add(wid)
                instr = inline(body) if body else ""
                out.append(
                    '<div class="wb" id="%s" data-slug="%s"><p class="wb-title">Activity</p>'
                    '<p class="wb-instructions">%s</p><div class="wb-body"></div>'
                    '<div class="wb-tools"><button type="button" class="wb-btn secondary" data-print>Print this page</button></div></div>'
                    % (wid, slug, instr)
                )
            elif kind == "callout":
                ckind = (args[0] if args else "note").lower()
                title = " ".join(args[1:]) if len(args) > 1 else ""
                if not title:
                    title = ckind.capitalize()
                inner = md_to_html(body, ctx, section_title) if body else ""
                out.append(
                    '<aside class="callout %s"><p class="callout-title">%s</p>%s</aside>'
                    % (html.escape(ckind), html.escape(title), inner)
                )
            elif kind == "hr":
                out.append("<hr/>")
            else:
                out.append("<p>%s</p>" % inline(stripped))
            continue

        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            text_h = stripped[level:].strip()
            hlevel = min(max(level, 2), 5)
            i += 1
            if first_heading and level == 2:
                first_heading = False
                anchor = ctx.section_id
                ctx.ids.add(anchor)
                out.append('<h2>%s</h2>' % inline(text_h))
                ctx.search.append({"t": inline(text_h), "a": anchor, "s": section_title, "x": ""})
                continue
            anchor = ctx.unique(slugify(text_h))
            out.append('<h%d id="%s">%s</h%d>' % (hlevel, anchor, inline(text_h), hlevel))
            ctx.search.append({"t": inline(text_h), "a": anchor, "s": section_title, "x": ""})
            continue

        if stripped.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            if len(rows) >= 2 and all(re.match(r"^:?-{2,}:?$", c.replace(" ", "")) for c in rows[1]):
                head = rows[0]
                body_rows = rows[2:]
            else:
                head = rows[0]
                body_rows = rows[1:]
            out.append("<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % (
                "".join("<th>%s</th>" % inline(c) for c in head),
                "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % inline(c) for c in r) for r in body_rows),
            ))
            continue

        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf)))
            continue

        if re.match(r"^\s*([-*]|\d+\.)\s+", raw):
            block, i = parse_lists(lines, i, len(raw) - len(raw.lstrip()))
            out.append(block)
            continue

        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", stripped):
            out.append("<hr/>")
            i += 1
            continue

        buf = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith(("#", "|", ">", ":::", "```"))
                    or re.match(r"^\s*([-*]|\d+\.)\s+", lines[i])
                    or re.match(r"^(-{3,}|\*{3,}|_{3,})$", nxt)):
                break
            buf.append(nxt)
            i += 1
        para = " ".join(buf)
        out.append("<p>%s</p>" % inline(para))
        if ctx.search and ctx.search[-1].get("x") == "" and ctx.search[-1]["a"] != ctx.section_id:
            ctx.search[-1]["x"] = para[:150]
    return "\n".join(out)


def load_widgets():
    data = {}
    for name in sorted(os.listdir(WIDGETS)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(WIDGETS, name), "r", encoding="utf-8") as fh:
            w = json.load(fh)
        data[w["slug"]] = w
    return data


def build_html(order, widgets):
    ctx = Ctx()
    sections_html = []
    toc_html = []
    unit_map = {}
    for u in order["units"]:
        for cid in u["chapters"]:
            unit_map[cid] = u

    for idx, sec in enumerate(order["sections"]):
        path = os.path.join(CONTENT, sec["file"])
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
        ctx.section_id = sec["id"]
        body = md_to_html(text, ctx, sec["title"])

        prev_id = order["sections"][idx - 1]["id"] if idx > 0 else None
        next_id = order["sections"][idx + 1]["id"] if idx + 1 < len(order["sections"]) else None
        prev_title = order["sections"][idx - 1]["title"] if idx > 0 else ""
        next_title = order["sections"][idx + 1]["title"] if idx + 1 < len(order["sections"]) else ""

        nav = ['<nav class="secnav" aria-label="Section navigation">']
        if prev_id:
            nav.append('<a href="#%s">&larr; %s</a>' % (prev_id, html.escape(prev_title)))
        nav.append('<a href="#toc" data-goto="#toc">Contents</a>')
        if next_id:
            nav.append('<a href="#%s">%s &rarr;</a>' % (next_id, html.escape(next_title)))
        nav.append('<span class="spacer"></span>')
        nav.append('<button type="button" data-export-section="%s">Print / Export completed workshop</button>' % sec["id"])
        nav.append('<button type="button" data-print>Print</button>')
        nav.append("</nav>")
        sections_html.append(
            '<section class="booksec" id="%s" aria-labelledby="%s">%s%s</section>'
            % (sec["id"], sec["id"], body, "".join(nav))
        )

        if sec.get("unit"):
            u = unit_map.get(sec["id"])
            if u and toc_html and toc_html[-1].startswith("<p class=\"unit\">"):
                toc_html.append('<li><a href="#%s">%s</a></li>' % (sec["id"], html.escape(sec["title"])))
            else:
                toc_html.append('<p class="unit">Unit %d: %s</p>' % (u["n"] if u else 0, html.escape(u["title"] if u else "")))
                toc_html.append('<li><a href="#%s">%s</a></li>' % (sec["id"], html.escape(sec["title"])))
        else:
            toc_html.append('<li><a href="#%s">%s</a></li>' % (sec["id"], html.escape(sec["title"])))

    with open(os.path.join(HERE, "assets_style.css"), "r", encoding="utf-8") as fh:
        css = fh.read()
    with open(os.path.join(HERE, "assets_script.js"), "r", encoding="utf-8") as fh:
        js = fh.read()

    data_blob = {"book": BOOK_ID, "widgets": widgets, "search": ctx.search}

    title_block = (
        '<header class="masthead"><div class="brand"><div>'
        '<h1>%s</h1><p class="sub">%s</p></div>'
        '<p class="credits">Prepared by Minimax 3.1 Flash through BLACKICE &middot; Apache-2.0 licensed</p>'
        '</div><div class="tools">'
        '<label class="visually-hidden" for="book-search">Search the book</label>'
        '<input type="search" id="book-search" placeholder="Search headings and topics (try: thesis, comma splice, MLA)" autocomplete="off"/>'
        '<button type="button" data-print>Print</button>'
        '</div><div class="search-results" id="search-results" aria-live="polite"></div></header>'
        % (html.escape(BOOK_TITLE), html.escape(BOOK_SUBTITLE))
    )

    doc = (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8"/>\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1"/>\n'
        '<meta name="description" content="%s"/>\n'
        "<title>%s &mdash; %s</title>\n<style>%s</style>\n</head>\n<body>\n"
        '<a class="skip" href="#main">Skip to content</a>\n%s\n'
        '<div class="layout">\n'
        '<nav id="toc" aria-label="Contents"><h2>Contents</h2><ol>%s</ol></nav>\n'
        '<main id="main" tabindex="-1">%s</main>\n</div>\n'
        '<script id="wb-data" type="application/json">%s</script>\n'
        "<script>%s</script>\n</body>\n</html>\n"
        % (
            html.escape("%s: an interactive English Composition I textbook and workbook. Original prose and exercises, zero runtime network cost." % BOOK_TITLE),
            html.escape(BOOK_TITLE),
            html.escape(BOOK_SUBTITLE),
            css,
            title_block,
            "".join(toc_html),
            "".join(sections_html),
            json.dumps(data_blob).replace("</", "<\\/"),
            js,
        )
    )
    return doc, ctx


def write_lms_csvs(widgets):
    lms = os.path.join(ROOT, "lms")
    os.makedirs(lms, exist_ok=True)
    scorer = widgets.get("ap01-scorer")
    if not scorer:
        return
    rows = []
    max_level = scorer.get("maxLevel", 4)
    for c in scorer["criteria"]:
        rows.append([c["name"], str(c["weight"]), str(max_level),
                     c["levels"].get("1", ""), c["levels"].get("2", ""),
                     c["levels"].get("3", ""), c["levels"].get("4", "")])
    header = ["criterion", "weight", "max_level", "level_1", "level_2", "level_3", "level_4"]
    with open(os.path.join(lms, "canvas-rubric-r10.csv"), "w", encoding="utf-8", newline="") as fh:
        fh.write(",".join(header) + "\n")
        for r in rows:
            fh.write(",".join('"' + c.replace('"', '""') + '"' for c in r) + "\n")
    with open(os.path.join(lms, "moodle-rubric-r10.csv"), "w", encoding="utf-8", newline="") as fh:
        fh.write(",".join(header) + "\n")
        for r in rows:
            fh.write(",".join('"' + c.replace('"', '""') + '"' for c in r) + "\n")


def main():
    with open(os.path.join(HERE, "order.json"), "r", encoding="utf-8") as fh:
        order = json.load(fh)
    widgets = load_widgets()
    doc, ctx = build_html(order, widgets)
    os.makedirs(BUILD, exist_ok=True)
    out_name = "%s.html" % BOOK_TITLE
    out_path = os.path.join(ROOT, out_name)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    index_path = os.path.join(ROOT, "index.html")
    with open(index_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    with open(os.path.join(BUILD, "build-report.json"), "w", encoding="utf-8") as fh:
        json.dump({
            "book": BOOK_TITLE,
            "sections": len(order["sections"]),
            "widgets": len(widgets),
            "widget_instances": ctx.widget_seq,
            "figures": len([f for f in os.listdir(FIGURES) if f.endswith(".svg")]),
            "search_entries": len(ctx.search),
            "missing_widgets": sorted(set(ctx.missing_widgets)),
            "missing_figures": sorted(set(ctx.missing_figures)),
            "bytes": len(doc.encode("utf-8")),
        }, fh, indent=2)
    write_lms_csvs(widgets)
    print("built %s (%d bytes) and index.html" % (out_name, len(doc.encode("utf-8"))))
    print("sections=%d widgets=%d search=%d" % (len(order["sections"]), len(widgets), len(ctx.search)))
    if ctx.missing_widgets:
        print("MISSING WIDGETS: %s" % sorted(set(ctx.missing_widgets)))
    if ctx.missing_figures:
        print("MISSING FIGURES: %s" % sorted(set(ctx.missing_figures)))
    return 1 if (ctx.missing_widgets or ctx.missing_figures) else 0


if __name__ == "__main__":
    raise SystemExit(main())
