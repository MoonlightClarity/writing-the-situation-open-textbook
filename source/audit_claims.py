"""Claims gate: the prose must agree with the data it describes.

  python source/audit_claims.py

Checks that every numeric claim in the book matches the artifact it describes:
activity counts in prose against the widget data, no activity rendered twice on
the same page, assessment weights that sum to 100 and that support the stated
process share, contiguous open-access resource ids, and the counts published in
the README and front matter.
"""

from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT = os.path.join(HERE, "content")
WIDGETS = os.path.join(HERE, "widgets")
FIGURES = os.path.join(HERE, "figures")

WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13,
    "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20,
}
NUMWORD = "|".join(sorted(WORDS, key=len, reverse=True))
CLAIM = re.compile(r"\b(%s|\d{1,3})\s+(questions?|items?|fields?|boxes|pairs?|words?|phrases?|passages?|sentences?|entries|entry|sources?|criteria|criterion|prompts?)\b" % NUMWORD, re.I)


def value(token):
    token = token.lower()
    if token.isdigit():
        return int(token)
    return WORDS.get(token)


def widget_counts():
    counts = {}
    for name in sorted(os.listdir(WIDGETS)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(WIDGETS, name), "r", encoding="utf-8") as fh:
            w = json.load(fh)
        t = w["type"]
        if t == "mc":
            counts[w["slug"]] = {"questions": len(w.get("questions", [])), "items": len(w.get("questions", []))}
        elif t == "form":
            n = len(w.get("fields", []))
            counts[w["slug"]] = {"fields": n, "boxes": n}
        elif t == "match":
            n = len(w.get("left", []))
            counts[w["slug"]] = {"words": n, "phrases": n, "items": n}
        elif t == "combine":
            n = len(w.get("items", []))
            counts[w["slug"]] = {"pairs": n, "sentences": n, "items": n}
        elif t == "annotate":
            counts[w["slug"]] = {"passages": 1, "sentences": len(w.get("segments", []))}
        elif t == "scorer":
            n = len(w.get("criteria", []))
            counts[w["slug"]] = {"criteria": n, "items": n}
        elif t == "checklist":
            n = len(w.get("items", []))
            counts[w["slug"]] = {"items": n, "comments": n}
        elif t == "prompts":
            n = w.get("count", 0)
            counts[w["slug"]] = {"questions": n, "prompts": n}
        else:
            counts[w["slug"]] = {}
    return counts


def content_files():
    return sorted(f for f in os.listdir(CONTENT) if f.endswith(".md"))


def read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def main():
    problems = []
    counts = widget_counts()
    texts = {f: read(os.path.join(CONTENT, f)) for f in content_files()}

    # 1. numeric claims about activities ---------------------------------
    for fname, text in texts.items():
        seen = {}
        for m in re.finditer(r"::: widget (\S+)\n(.*?)\n:::", text, re.S):
            slug, body = m.group(1), m.group(2)
            seen[slug] = seen.get(slug, 0) + 1
            if slug not in counts:
                problems.append("%s: widget %s has no data file" % (fname, slug))
                continue
            for cm in CLAIM.finditer(body):
                noun = cm.group(2).lower().rstrip("s")
                want = value(cm.group(1))
                have = counts[slug].get(noun)
                if have is None:
                    continue
                if want != have:
                    problems.append(
                        "%s: %s claims %s %s but the data has %d"
                        % (fname, slug, cm.group(1), cm.group(2), have)
                    )
        for slug, n in seen.items():
            if n > 1:
                problems.append("%s: activity %s is rendered %d times on the same page" % (fname, slug, n))

    # 2. assessment weights -------------------------------------------------
    ap05 = texts.get("ap05-instructor-resources.md", "")
    block = re.search(r"\| Assignment \| Weight \| Rubric \|(.*?)\n\n", ap05, re.S)
    if not block:
        problems.append("ap05: assessment table not found")
    else:
        rows = re.findall(r"\|\s*([^|]+?)\s*\|\s*(\d+)%\s*\|\s*([^|]*?)\s*\|", block.group(1))
        weights = [(r[0], int(r[1])) for r in rows]
        if sum(w for _, w in weights) != 100:
            problems.append("ap05: assessment weights sum to %d, expected 100" % sum(w for _, w in weights))
        m = re.search(r"(\d{2})% of the grade", ap05)
        if m:
            stated = int(m.group(1))
            process = sum(w for name, w in weights if re.search(
                r"portfolio|peer-review|sentence set|research log", name, re.I))
            if abs(process - stated) > 2:
                problems.append(
                    "ap05: claims %d%% of the grade is attached to the composing process, but the table puts %d%% there"
                    % (stated, process)
                )

    # 3. open-access resource ids ------------------------------------------
    res = texts.get("open-access-resources.md", "")
    ids = re.findall(r"\|\s*(W\d{2})\s*\|", res)
    expected = ["W%02d" % i for i in range(1, len(ids) + 1)]
    if ids != expected:
        problems.append("open-access resources: ids are not contiguous W01..W%02d" % len(ids))
    if len(ids) != 30:
        problems.append("open-access resources: %d entries, expected 30" % len(ids))

    # 4. counts published in the README and the front matter ----------------
    readme = read(os.path.join(ROOT, "README.md"))
    book = os.path.join(ROOT, "Writing the Situation.html")
    actual_bytes = os.path.getsize(book) if os.path.exists(book) else 0
    m = re.search(r"([\d,]+) bytes", readme)
    if m and int(m.group(1).replace(",", "")) != actual_bytes:
        problems.append("README: states %s bytes, the delivered file is %d" % (m.group(1), actual_bytes))
    m = re.search(r"(\d+) interactive activities", readme)
    if m and int(m.group(1)) != len(counts):
        problems.append("README: states %s activities, the source holds %d" % (m.group(1), len(counts)))
    m = re.search(r"(\d+) instructional figures", readme)
    n_figs = len([f for f in os.listdir(FIGURES) if f.endswith(".svg")])
    if m and int(m.group(1)) != n_figs:
        problems.append("README: states %s figures, the source holds %d" % (m.group(1), n_figs))
    with open(os.path.join(HERE, "order.json"), "r", encoding="utf-8") as fh:
        order = json.load(fh)
    n_sections = len(order["sections"])
    n_workshops = len([s for s in order["sections"] if s.get("kind") == "workshop"])
    n_appendix = len([s for s in order["sections"] if s.get("kind") == "appendix"])
    n_units = len(order.get("units", []))
    fm = texts.get("00-front-matter.md", "")
    for claim, expected_n, label in (
        (r"Ten workshops", n_workshops, "workshops"),
        (r"Five appendices", n_appendix, "appendices"),
        (r"Four units", n_units, "units"),
        (r"(\d+) verified open-access web resources", len(ids), "open-access resources"),
    ):
        mm = re.search(claim, fm)
        if not mm:
            problems.append("front matter: missing the claim %s" % claim)
            continue
        got = mm.group(1) if mm.re.groups else None
        if got is None:
            spelled = WORDS.get(mm.group(0).split()[0].lower())
            if spelled is not None and spelled != expected_n:
                problems.append("front matter: claims %d %s, the book has %d" % (spelled, label, expected_n))
        elif int(got) != expected_n:
            problems.append("front matter: claims %s %s, the book has %d" % (got, label, expected_n))

    for p in problems:
        print("FAIL " + p)
    print("checked %d content files, %d activities, %d resources" % (len(texts), len(counts), len(ids)))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
