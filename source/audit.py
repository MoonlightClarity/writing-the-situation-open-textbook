"""Audit gates for the textbook source tree.

  python source/audit_order.py
  python source/audit_slo.py
  python source/audit_refs.py
  python source/audit_names.py

Each script exits 0 when its gate passes and prints every failure it found.
"""

from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")
WIDGETS = os.path.join(HERE, "widgets")
FIGURES = os.path.join(HERE, "figures")


def load_order():
    with open(os.path.join(HERE, "order.json"), "r", encoding="utf-8") as fh:
        return json.load(fh)


def content_files():
    return sorted(f for f in os.listdir(CONTENT) if f.endswith(".md"))


def read(path):
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read()


def all_text():
    return {f: read(os.path.join(CONTENT, f)) for f in content_files()}


def audit_order():
    order = load_order()
    problems = []
    on_disk = set(content_files())
    in_order = set()
    for sec in order["sections"]:
        in_order.add(sec["file"])
        if not os.path.exists(os.path.join(CONTENT, sec["file"])):
            problems.append("order lists a missing file: " + sec["file"])
    for orphan in sorted(on_disk - in_order):
        problems.append("file on disk is not in the build order: " + orphan)
    ids = [s["id"] for s in order["sections"]]
    if len(ids) != len(set(ids)):
        problems.append("duplicate section ids in order.json")
    if len(order["sections"]) != len(in_order):
        problems.append("section count does not match file count")
    return problems


def audit_slo():
    problems = []
    spec = read(os.path.join(HERE, "CURRICULUM_SPEC.md"))
    slos = sorted(set(re.findall(r"\bSLO-(\d+)\b", spec)), key=int)
    if not slos:
        problems.append("no SLOs found in CURRICULUM_SPEC.md")
    texts = all_text()
    mapped = read(os.path.join(CONTENT, "ap05-instructor-resources.md"))
    for n in slos:
        token = "SLO-" + n
        taught = [f for f, t in texts.items() if token in t and f.startswith("ch")]
        if not taught:
            problems.append("%s is not taught in any chapter" % token)
        if not re.search(r"\|\s*%s\s*\|" % token, mapped):
            problems.append("%s has no row in the instructor course map" % token)
    declared = set(re.findall(r"\bSLO-(\d+)\b", " ".join(texts.values())))
    unknown = declared - set(slos)
    for u in sorted(unknown):
        problems.append("content references SLO-%s, which is not declared in the spec" % u)
    return problems


def audit_refs():
    problems = []
    order = load_order()
    section_ids = set(s["id"] for s in order["sections"])
    texts = all_text()
    widget_slugs = set()
    for name in os.listdir(WIDGETS):
        if name.endswith(".json"):
            with open(os.path.join(WIDGETS, name), "r", encoding="utf-8") as fh:
                widget_slugs.add(json.load(fh)["slug"])
    figure_slugs = set(f[:-4] for f in os.listdir(FIGURES) if f.endswith(".svg"))
    res = read(os.path.join(CONTENT, "open-access-resources.md"))
    w_ids = set(re.findall(r"\|\s*(W\d{2})\s*\|", res))
    rubrics = set(re.findall(r"\bR(\d{1,2})\b", read(os.path.join(CONTENT, "ap01-rubrics.md"))))

    for fname, text in texts.items():
        for anchor in re.findall(r"\]\(#([^\)]+)\)", text):
            if anchor in section_ids:
                continue
            problems.append("%s: link to unknown section anchor #%s" % (fname, anchor))
        for slug in re.findall(r":::\s+figure\s+(\S+)", text):
            if slug not in figure_slugs:
                problems.append("%s: unknown figure %s" % (fname, slug))
        for slug in re.findall(r":::\s+widget\s+(\S+)", text):
            if slug not in widget_slugs:
                problems.append("%s: unknown widget %s" % (fname, slug))
        for wid in re.findall(r"\b(W\d{2})\b", text):
            if wid not in w_ids:
                problems.append("%s: references %s, which is not in the resources table" % (fname, wid))
        for rid in re.findall(r"\bR(\d{1,2})\b", text):
            if int(rid) <= 11 and rid not in rubrics:
                problems.append("%s: references rubric R%s, which is not defined" % (fname, rid))
    return problems


def audit_names():
    problems = []
    texts = all_text()
    canonical = {
        "Nadia": ["Nadia Okonkwo"],
        "Marcus": ["Marcus Reyes"],
        "Priya": ["Priya Raman"],
        "Theo": ["Theo Lindqvist"],
        "Farkas": ["Alina Farkas"],
        "Rookery": ["Rookery", "Rookery Times", "Rookery Transit Alliance", "Rookery Community Clinic"],
        "Route": ["Route 14"],
        "Kestrel": ["Kestrel State University", "Kestrel Writing Center", "Kestrel State"],
    }
    joined = "\n".join(texts.values())
    for first, allowed in canonical.items():
        variants = set(re.findall(r"\b%s\s+[A-Z][a-zA-Z'\-]+" % first, joined))
        for v in sorted(variants):
            ok = any(a == v or a.startswith(v) or v.startswith(a) for a in allowed)
            if not ok:
                problems.append("name variant found (expected %s): %s" % (" / ".join(allowed), v))
    required = ["Nadia Okonkwo", "Marcus Reyes", "Priya Raman", "Theo Lindqvist", "Alina Farkas",
                "Rookery", "Route 14", "Kestrel State University"]
    for ok in required:
        if ok not in joined:
            problems.append("canonical name never appears: %s" % ok)
    terms = {
        "rhetorical situation": "rhetorical situation",
        "comma splice": "comma splice",
        "topic sentence": "topic sentence",
        "works-cited": "works-cited",
        "argument map": "argument map",
    }
    for label, token in terms.items():
        if token not in joined.lower():
            problems.append("core term missing from the text: %s" % label)
    drift = ["rhetorical-situation", "comma-splice", "works cited page", "topic-sentence"]
    for bad in drift:
        if bad in joined:
            problems.append("terminology drift found: %s" % bad)
    return problems


GATES = {
    "audit_order": audit_order,
    "audit_slo": audit_slo,
    "audit_refs": audit_refs,
    "audit_names": audit_names,
}


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else None
    names = [name] if name else list(GATES)
    failed = False
    for n in names:
        problems = GATES[n]()
        if problems:
            failed = True
            print("FAIL %s" % n)
            for p in problems:
                print("  - " + p)
        else:
            print("PASS %s" % n)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
