"""Verifies that no SVG label overflows its box or the canvas.

Run:  python source/check_svg.py [path/to/figures]
Exit code 0 means every figure passed.
"""

from __future__ import annotations

import os
import sys
import xml.etree.ElementTree as ET

from PIL import ImageFont

SVG_NS = "{http://www.w3.org/2000/svg}"
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
_cache = {}


def font(path: str, size: int):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def measure(text: str, font_name: str, size: int) -> float:
    path = os.path.join(FONT_DIR, font_name)
    if not os.path.exists(path):
        raise SystemExit("missing font file: " + path)
    return font(path, size).getlength(text)


def check(path: str) -> list:
    problems = []
    tree = ET.parse(path)
    root = tree.getroot()
    name = os.path.basename(path)

    vb = root.get("viewBox", "").split()
    if len(vb) != 4:
        return ["%s: missing or malformed viewBox" % name]
    cw, ch = float(vb[2]), float(vb[3])

    titles = root.findall(SVG_NS + "title")
    descs = root.findall(SVG_NS + "desc")
    if not titles or not (titles[0].text or "").strip():
        problems.append("%s: missing <title>" % name)
    if not descs or not (descs[0].text or "").strip():
        problems.append("%s: missing <desc>" % name)

    ids = {}
    for el in root.iter():
        eid = el.get("id")
        if eid:
            if eid in ids:
                problems.append("%s: duplicate id %s" % (name, eid))
            ids[eid] = True

    for el in root.iter(SVG_NS + "text"):
        content = "".join(el.itertext()).strip()
        box = el.get("data-box")
        fname = el.get("data-font")
        size = el.get("data-size")
        if not box or not fname or not size:
            problems.append("%s: text without measurement metadata: %r" % (name, content[:40]))
            continue
        bx, by, bw, bh = [float(v) for v in box.split(",")]
        try:
            width = measure(content, fname, int(float(size)))
        except Exception as exc:  # pragma: no cover
            problems.append("%s: cannot measure %r (%s)" % (name, content[:40], exc))
            continue
        if width > bw + 0.5:
            problems.append(
                "%s: label overflows its box by %.1fpx: %r (text %.1f > box %.1f)"
                % (name, width - bw, content[:44], width, bw)
            )
        if bx < -0.5 or by < -0.5 or bx + bw > cw + 0.5 or by + bh > ch + 0.5:
            problems.append(
                "%s: box outside canvas (%.1f,%.1f %.1fx%.1f in %.0fx%.0f): %r"
                % (name, bx, by, bw, bh, cw, ch, content[:44])
            )
    return problems


def main() -> int:
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "figures")
    if not os.path.isdir(target):
        print("no figures directory: " + target)
        return 1
    files = sorted(f for f in os.listdir(target) if f.endswith(".svg"))
    if not files:
        print("no SVG figures found in " + target)
        return 1
    all_problems = []
    for f in files:
        all_problems.extend(check(os.path.join(target, f)))
    for p in all_problems:
        print("FAIL " + p)
    print("checked %d figures, %d problems" % (len(files), len(all_problems)))
    return 0 if not all_problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
