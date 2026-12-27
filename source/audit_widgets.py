"""Structural gate for every interactive widget in the book.

Checks each widget file against the contract its type implies: required keys,
answer keys that match the options actually offered, annotations that cover
every segment, matching pairs that cover every row, and so on. It also checks
that every widget file is referenced by a content file and that every widget a
content file names exists. Run:  python audit_widgets.py
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WIDGETS = os.path.join(HERE, "widgets")
CONTENT = os.path.join(HERE, "content")

KNOWN_TYPES = {"mc", "form", "scorer", "annotate", "prompts", "combine", "match", "checklist"}
FORM_KINDS = {"text", "textarea", "number"}
DIRECTIVE = re.compile(r"^:::\s*widget\s+([A-Za-z0-9_-]+)\s*$", re.M)


def load_widgets():
    out = {}
    for name in sorted(os.listdir(WIDGETS)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(WIDGETS, name), "r", encoding="utf-8") as fh:
            out[name[:-5]] = json.load(fh)
    return out


def used_slugs():
    used = {}
    for name in sorted(os.listdir(CONTENT)):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(CONTENT, name), "r", encoding="utf-8") as fh:
            text = fh.read()
        for slug in DIRECTIVE.findall(text):
            used.setdefault(slug, []).append(name)
    return used


def need_text(problems, where, field, value):
    if not isinstance(value, str) or not value.strip():
        problems.append("%s: %s must be non-empty text" % (where, field))


def check_common(problems, slug, w):
    if w.get("slug") != slug:
        problems.append("%s: slug field %r does not match the file name" % (slug, w.get("slug")))
    if w.get("type") not in KNOWN_TYPES:
        problems.append("%s: unknown type %r" % (slug, w.get("type")))
        return False
    need_text(problems, slug, "title", w.get("title"))
    need_text(problems, slug, "instructions", w.get("instructions"))
    return True


def check_mc(problems, slug, w):
    qs = w.get("questions")
    if not isinstance(qs, list) or not qs:
        problems.append("%s: mc needs a non-empty questions list" % slug)
        return
    seen = set()
    for q in qs:
        qid = q.get("id")
        if not qid:
            problems.append("%s: a question has no id" % slug)
            continue
        if qid in seen:
            problems.append("%s: duplicate question id %r" % (slug, qid))
        seen.add(qid)
        need_text(problems, "%s %s" % (slug, qid), "prompt", q.get("prompt"))
        opts = q.get("options")
        if not isinstance(opts, list) or len(opts) < 2:
            problems.append("%s %s: needs at least two options" % (slug, qid))
            continue
        ids = [o.get("id") for o in opts]
        if len(set(ids)) != len(ids):
            problems.append("%s %s: duplicate option ids" % (slug, qid))
        for o in opts:
            need_text(problems, "%s %s" % (slug, qid), "option %s" % o.get("id"), o.get("text"))
        if q.get("answer") not in ids:
            problems.append("%s %s: answer %r is not one of the options %r" % (slug, qid, q.get("answer"), ids))
        need_text(problems, "%s %s" % (slug, qid), "explanation", q.get("explanation"))


def check_form(problems, slug, w):
    fields = w.get("fields")
    if not isinstance(fields, list) or not fields:
        problems.append("%s: form needs a non-empty fields list" % slug)
        return
    seen = set()
    for f in fields:
        fid = f.get("id")
        if not fid:
            problems.append("%s: a field has no id" % slug)
            continue
        if fid in seen:
            problems.append("%s: duplicate field id %r" % (slug, fid))
        seen.add(fid)
        need_text(problems, "%s %s" % (slug, fid), "label", f.get("label"))
        if f.get("kind") not in FORM_KINDS:
            problems.append("%s %s: unknown field kind %r" % (slug, fid, f.get("kind")))
        chk = f.get("check")
        if isinstance(chk, dict):
            for key, val in chk.items():
                if key in ("minWords", "maxWords") and (not isinstance(val, int) or val < 0):
                    problems.append("%s %s: check.%s must be a non-negative integer" % (slug, fid, key))
                if key == "anyOfWords" and not isinstance(val, list):
                    problems.append("%s %s: check.anyOfWords must be a list" % (slug, fid))


def check_scorer(problems, slug, w):
    need_text(problems, slug, "formula", w.get("formula"))
    max_level = w.get("maxLevel")
    if not isinstance(max_level, int) or max_level < 2:
        problems.append("%s: maxLevel must be an integer of at least 2" % slug)
        return
    crit = w.get("criteria")
    if not isinstance(crit, list) or not crit:
        problems.append("%s: scorer needs a non-empty criteria list" % slug)
        return
    seen = set()
    total = 0
    for c in crit:
        cid = c.get("id")
        if not cid:
            problems.append("%s: a criterion has no id" % slug)
            continue
        if cid in seen:
            problems.append("%s: duplicate criterion id %r" % (slug, cid))
        seen.add(cid)
        need_text(problems, "%s %s" % (slug, cid), "name", c.get("name"))
        weight = c.get("weight")
        if not isinstance(weight, (int, float)) or weight <= 0:
            problems.append("%s %s: weight must be a positive number" % (slug, cid))
        else:
            total += weight
        levels = c.get("levels")
        if not isinstance(levels, dict):
            problems.append("%s %s: levels must be an object" % (slug, cid))
            continue
        for level in range(1, max_level + 1):
            key = str(level)
            if key not in levels:
                problems.append("%s %s: no descriptor for level %s" % (slug, cid, key))
            else:
                need_text(problems, "%s %s" % (slug, cid), "level %s descriptor" % key, levels[key])
    if abs(total - 100) > 1e-9:
        problems.append("%s: criterion weights sum to %s, not 100" % (slug, total))


def check_annotate(problems, slug, w):
    tags = w.get("tags")
    segs = w.get("segments")
    if not isinstance(tags, list) or not tags:
        problems.append("%s: annotate needs tags" % slug)
        return
    if not isinstance(segs, list) or not segs:
        problems.append("%s: annotate needs segments" % slug)
        return
    tag_ids = [t.get("id") for t in tags]
    if len(set(tag_ids)) != len(tag_ids):
        problems.append("%s: duplicate tag ids" % slug)
    for t in tags:
        need_text(problems, slug, "tag %s label" % t.get("id"), t.get("label"))
    seg_ids = [s.get("id") for s in segs]
    if len(set(seg_ids)) != len(seg_ids):
        problems.append("%s: duplicate segment ids" % slug)
    for s in segs:
        need_text(problems, slug, "segment %s text" % s.get("id"), s.get("text"))
    key = w.get("key")
    if not isinstance(key, dict):
        problems.append("%s: annotate needs a key map" % slug)
        return
    missing = [i for i in seg_ids if i not in key]
    if missing:
        problems.append("%s: key map does not cover segments %r" % (slug, missing))
    extra = [i for i in key if i not in seg_ids]
    if extra:
        problems.append("%s: key map names unknown segments %r" % (slug, extra))
    for seg, tag in key.items():
        if tag not in tag_ids:
            problems.append("%s: segment %s is keyed to unknown tag %r" % (slug, seg, tag))
    need_text(problems, slug, "explanation", w.get("explanation"))


def check_prompts(problems, slug, w):
    count = w.get("count")
    if not isinstance(count, int) or count < 1:
        problems.append("%s: prompts needs a positive count" % slug)
    pools = w.get("pools")
    if not isinstance(pools, dict) or not pools:
        problems.append("%s: prompts needs pools" % slug)
        return
    for name, items in pools.items():
        if not isinstance(items, list) or not items:
            problems.append("%s: pool %r is empty" % (slug, name))
            continue
        for item in items:
            need_text(problems, slug, "pool %r item" % name, item)


def check_combine(problems, slug, w):
    items = w.get("items")
    if not isinstance(items, list) or not items:
        problems.append("%s: combine needs items" % slug)
        return
    seen = set()
    for it in items:
        iid = it.get("id")
        if not iid:
            problems.append("%s: a combine item has no id" % slug)
            continue
        if iid in seen:
            problems.append("%s: duplicate combine item id %r" % (slug, iid))
        seen.add(iid)
        sents = it.get("sentences")
        if not isinstance(sents, list) or len(sents) < 2:
            problems.append("%s %s: needs at least two sentences to combine" % (slug, iid))
        acc = it.get("accepted")
        if not isinstance(acc, list) or not acc:
            problems.append("%s %s: needs at least one accepted answer" % (slug, iid))
        else:
            for a in acc:
                need_text(problems, "%s %s" % (slug, iid), "accepted answer", a)


def check_match(problems, slug, w):
    left = w.get("left")
    right = w.get("right")
    pairs = w.get("pairs")
    if not isinstance(left, list) or not left:
        problems.append("%s: match needs left items" % slug)
        return
    if not isinstance(right, list) or not right:
        problems.append("%s: match needs right items" % slug)
        return
    if len(left) != len(right):
        problems.append("%s: %d left items but %d right items" % (slug, len(left), len(right)))
    for item in left + right:
        need_text(problems, slug, "item %s text" % item.get("id"), item.get("text"))
    if not isinstance(pairs, dict):
        problems.append("%s: match needs a pairs map" % slug)
        return
    left_ids = [i.get("id") for i in left]
    right_ids = [i.get("id") for i in right]
    for lid, rid in pairs.items():
        if lid not in left_ids:
            problems.append("%s: pairs names unknown left item %r" % (slug, lid))
        if rid not in right_ids:
            problems.append("%s: pairs maps %r to unknown right item %r" % (slug, lid, rid))
    missing = [i for i in left_ids if i not in pairs]
    if missing:
        problems.append("%s: pairs does not cover left items %r" % (slug, missing))


def check_checklist(problems, slug, w):
    items = w.get("items")
    if not isinstance(items, list) or not items:
        problems.append("%s: checklist needs items" % slug)
        return
    seen = set()
    for it in items:
        iid = it.get("id")
        if not iid:
            problems.append("%s: a checklist item has no id" % slug)
            continue
        if iid in seen:
            problems.append("%s: duplicate checklist item id %r" % (slug, iid))
        seen.add(iid)
        need_text(problems, "%s %s" % (slug, iid), "label", it.get("label"))


CHECKS = {
    "mc": check_mc,
    "form": check_form,
    "scorer": check_scorer,
    "annotate": check_annotate,
    "prompts": check_prompts,
    "combine": check_combine,
    "match": check_match,
    "checklist": check_checklist,
}


def main():
    problems = []
    widgets = load_widgets()
    used = used_slugs()
    for slug, w in widgets.items():
        if not check_common(problems, slug, w):
            continue
        CHECKS[w["type"]](problems, slug, w)
    for slug in used:
        if slug not in widgets:
            problems.append("content names widget %r but no widget file exists" % slug)
    for slug in widgets:
        if slug not in used:
            problems.append("widget %r is never used by any content file" % slug)
    if problems:
        print("FAIL audit_widgets")
        for p in problems:
            print("  - " + p)
        return 1
    print("PASS audit_widgets")
    print("checked %d widget files, %d widget types, %d referenced slugs"
          % (len(widgets), len({w["type"] for w in widgets.values()}), len(used)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
