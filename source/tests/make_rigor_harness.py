"""Build a development harness that renders one book widget with the book's own
engine, stylesheet and data. Used to exercise a single drill in a browser.
Run:  python make_rigor_harness.py
"""
import re
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
BOOK = ROOT / "Writing the Situation.html"
WIDGET = sys.argv[1] if len(sys.argv) > 1 else "ch10-rigor"

html = BOOK.read_text(encoding="utf-8")

m = re.search(r'<script id="wb-data" type="application/json">(.*?)</script>', html, re.S)
if not m:
    sys.exit("wb-data script not found")
data = m.group(1)

d = re.search(r'<div class="wb" id="([^"]+)" data-slug="' + WIDGET + r'".*?<div class="wb-tools">.*?</div></div>', html, re.S)
if not d:
    sys.exit("widget shell not found: " + WIDGET)
WIDGET_ID = d.group(1)
shell = d.group(0)

css = (ROOT / "source" / "assets_style.css").read_text(encoding="utf-8")
js = (ROOT / "source" / "assets_script.js").read_text(encoding="utf-8")

page = (
    "<!DOCTYPE html>\n"
    "<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\"/>\n"
    "<title>QA harness: widget " + WIDGET + " (development only)</title>\n"
    "<style>\n" + css + "\n</style>\n</head>\n<body>\n<main>\n"
    "<h1>QA harness: the " + WIDGET + " widget, rendered by the book engine</h1>\n"
    "<p>Development harness, not part of the book. It reuses the delivered book's own "
    "widget markup, widget data, stylesheet and script.\n</p>\n"
    + shell + "\n</main>\n"
    + '<script id="wb-data" type="application/json">\n' + data + "\n</script>\n"
    + "<script>\n" + js + "\n</script>\n</body>\n</html>\n"
)

out = ROOT / "source" / "tests" / "rigor_test.html"
out.write_text(page, encoding="utf-8")
print("wrote", out, len(page), "bytes")
