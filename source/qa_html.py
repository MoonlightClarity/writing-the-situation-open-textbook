"""HTML quality gate for the delivered textbook.

  python source/qa_html.py [path/to/Book.html]

Checks: balanced tags, unique ids, resolved internal anchors, no leftover build
directives, no runtime network or AI patterns in executable scripts or resource
tags, WCAG basics (skip link, heading order, label bindings, SVG titles), and
byte-for-byte parity between the book file and index.html.
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOOK = os.path.join(ROOT, "Writing the Situation.html")
INDEX = os.path.join(ROOT, "index.html")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "param", "source", "track", "wbr"}
NETWORK_PATTERNS = [
    (r"\bfetch\s*\(", "fetch()"),
    (r"\bXMLHttpRequest\b", "XMLHttpRequest"),
    (r"\bWebSocket\b", "WebSocket"),
    (r"\bEventSource\b", "EventSource"),
    (r"\bapiKey\b", "apiKey"),
    (r"\bopenai\b", "openai"),
    (r"\bnavigator\.sendBeacon\b", "sendBeacon"),
]


class Inspector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.ids = []
        self.anchors = []
        self.labels = set()
        self.controls = []
        self.scripts = []
        self._in_script = False
        self._script_type = ""
        self._script_buf = []
        self.headings = []
        self.svgs = 0
        self.svg_titled = 0
        self.svg_described = 0
        self._svg_depth = 0
        self._svg_has_title = False
        self._svg_has_desc = False
        self.resource_tags = []
        self.has_skip = False
        self.text_nodes = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.anchors.append(a["href"][1:])
        if tag == "label" and a.get("for"):
            self.labels.add(a["for"])
        if tag in ("input", "textarea", "select"):
            self.controls.append((tag, a.get("id"), a.get("aria-label")))
        if tag == "script":
            self._in_script = True
            self._script_type = a.get("type", "")
            self._script_buf = []
            if a.get("src"):
                self.resource_tags.append("script src=" + a["src"])
        if tag == "link" and a.get("href"):
            self.resource_tags.append("link href=" + a["href"])
        if tag == "img" and a.get("src"):
            self.resource_tags.append("img src=" + a["src"])
        if tag == "iframe" and a.get("src"):
            self.resource_tags.append("iframe src=" + a["src"])
        if tag == "svg":
            self.svgs += 1
            self._svg_depth = 1
            self._svg_has_title = False
            self._svg_has_desc = False
        elif self._svg_depth:
            self._svg_depth += 1
            if tag == "title":
                self._svg_has_title = True
            if tag == "desc":
                self._svg_has_desc = True
        if tag == "a" and a.get("class") == "skip":
            self.has_skip = True
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append((int(tag[1]), ""))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag in ("script", "link", "img", "iframe"):
            if tag == "script" and a.get("src"):
                self.resource_tags.append("script src=" + a["src"])

    def handle_endtag(self, tag):
        if tag == "script":
            self._in_script = False
            self.scripts.append((self._script_type, "".join(self._script_buf)))
            self._script_buf = []
        if self._svg_depth:
            self._svg_depth -= 1
            if self._svg_depth == 0:
                if self._svg_has_title:
                    self.svg_titled += 1
                if self._svg_has_desc:
                    self.svg_described += 1
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append("stray closing tag </%s>" % tag)
            return
        if self.stack[-1] != tag:
            self.errors.append("mismatched closing tag </%s> (open was <%s>)" % (tag, self.stack[-1]))
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
            return
        self.stack.pop()

    def handle_data(self, data):
        if self._in_script:
            self._script_buf.append(data)
        else:
            self.text_nodes.append(data)


def check(path):
    problems = []
    with open(path, "r", encoding="utf-8") as fh:
        doc = fh.read()
    p = Inspector()
    p.feed(doc)
    p.close()

    for err in p.errors:
        problems.append("tag balance: " + err)
    if p.stack:
        problems.append("tag balance: unclosed tags at end: %s" % ", ".join(p.stack[-8:]))

    dupes = sorted(set(i for i in p.ids if p.ids.count(i) > 1))
    if dupes:
        problems.append("duplicate element ids: %s" % ", ".join(dupes[:10]))

    idset = set(p.ids)
    for anchor in sorted(set(p.anchors)):
        if anchor and anchor not in idset:
            problems.append("broken internal anchor: #%s" % anchor)

    prose = "".join(p.text_nodes)
    for token in ("[[", ":::"):
        if token in prose:
            problems.append("leftover build directive in output: %s" % token)

    for stype, body in p.scripts:
        if stype and stype not in ("text/javascript", "application/javascript", "module"):
            continue
        for pattern, label in NETWORK_PATTERNS:
            if re.search(pattern, body):
                problems.append("forbidden runtime pattern in executable script: %s" % label)
    if p.resource_tags:
        problems.append("external resource tags: %s" % ", ".join(p.resource_tags))

    if not p.has_skip:
        problems.append("no skip link")

    levels = [h[0] for h in p.headings]
    if not levels or levels[0] != 1:
        problems.append("first heading is not h1")
    for i in range(1, len(levels)):
        if levels[i] > levels[i - 1] + 1:
            problems.append("heading level skipped: h%d after h%d" % (levels[i], levels[i - 1]))

    for tag, cid, aria in p.controls:
        if cid and cid in p.labels:
            continue
        if aria:
            continue
        problems.append("form control without a label binding: %s id=%s" % (tag, cid))

    if p.svgs and p.svg_titled != p.svgs:
        problems.append("%d of %d inline SVG figures lack a <title>" % (p.svgs - p.svg_titled, p.svgs))
    if p.svgs and p.svg_described != p.svgs:
        problems.append("%d of %d inline SVG figures lack a <desc>" % (p.svgs - p.svg_described, p.svgs))

    return problems, p


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else BOOK
    if not os.path.exists(target):
        print("delivered file not found: " + target)
        return 1
    problems, p = check(target)
    for pr in problems:
        print("FAIL " + pr)
    print("checked %s: %d ids, %d inline SVG figures, %d scripts" % (os.path.basename(target), len(p.ids), p.svgs, len(p.scripts)))
    if not problems:
        if os.path.exists(INDEX):
            h1 = hashlib.sha256(open(target, "rb").read()).hexdigest()
            h2 = hashlib.sha256(open(INDEX, "rb").read()).hexdigest()
            if h1 != h2:
                problems.append("index.html is not byte-identical to the book file")
                print("FAIL index.html hash mismatch")
            else:
                print("PASS index.html hash parity (" + h1[:16] + ")")
        else:
            problems.append("index.html is missing")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
