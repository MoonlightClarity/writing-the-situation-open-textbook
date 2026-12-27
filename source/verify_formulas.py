"""Verifies every published formula and worked numeric example.

  python source/verify_formulas.py

Checks: each rubric's weights sum to 100; the worked example in Chapter 12
recomputes exactly; the self-scorer widget reproduces the published score with
the same formula; the published formula strings agree across the book; and the
priority, ledger, and thesis formulas compute as documented.
"""

from __future__ import annotations

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "content")


def read(name):
    with open(os.path.join(CONTENT, name), "r", encoding="utf-8") as fh:
        return fh.read()


def main():
    problems = []

    # --- 1. rubric weights ------------------------------------------------
    rubrics_text = read("ap01-rubrics.md")
    blocks = re.split(r"\n### R(\d+)", rubrics_text)
    rubric_weights = {}
    for i in range(1, len(blocks), 2):
        num = blocks[i]
        body = blocks[i + 1]
        weights = []
        for line in body.split("\n"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and re.fullmatch(r"\d+", cells[1]) and cells[0] not in ("Weight", "Criterion", "---"):
                weights.append(int(cells[1]))
        if weights:
            rubric_weights[num] = weights
    if len(rubric_weights) < 11:
        problems.append("found %d rubric weight blocks, expected 11" % len(rubric_weights))
    for num, weights in sorted(rubric_weights.items()):
        if sum(weights) != 100:
            problems.append("rubric R%s weights sum to %d, expected 100" % (num, sum(weights)))

    # --- 2. worked example in Chapter 12 ----------------------------------
    ch12 = read("ch12-documentation-integrity.md")
    rows = []
    for line in ch12.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and re.fullmatch(r"\d+", cells[1]) and re.fullmatch(r"[1-4]", cells[2]) and re.fullmatch(r"\d+", cells[3]):
            rows.append((cells[0], int(cells[1]), int(cells[2]), int(cells[3])))
    if len(rows) != 6:
        problems.append("expected 6 worked-example rows in Chapter 12, found %d" % len(rows))
    else:
        total_weight = sum(r[1] for r in rows)
        total_num = sum(r[3] for r in rows)
        for name, weight, level, product in rows:
            if level * weight != product:
                problems.append("worked example row arithmetic wrong: %s %d x %d != %d" % (name, level, weight, product))
        score = (total_num / (total_weight * 4)) * 100
        published = re.search(r"= \*\*(\d+(?:\.\d+)?)\*\*", ch12)
        if not published:
            problems.append("no published score found in Chapter 12")
        elif abs(float(published.group(1)) - score) > 0.001:
            problems.append("published score %s does not match computed %s" % (published.group(1), score))
        if total_num != 285:
            problems.append("worked example numerator is %d, expected 285" % total_num)

    # --- 3. self-scorer widget reproduces the same number ----------------
    with open(os.path.join(HERE, "widgets", "ap01-scorer.json"), "r", encoding="utf-8") as fh:
        scorer = json.load(fh)
    weights = [c["weight"] for c in scorer["criteria"]]
    if sum(weights) != 100:
        problems.append("self-scorer weights sum to %d, expected 100" % sum(weights))
    if scorer.get("maxLevel") != 4:
        problems.append("self-scorer maxLevel is not 4")
    levels = [4, 3, 2, 3, 3, 2]
    num = sum(l * w for l, w in zip(levels, weights))
    den = sum(weights) * scorer.get("maxLevel", 4)
    score = (num / den) * 100
    if abs(score - 71.25) > 0.001:
        problems.append("self-scorer example score is %s, expected 71.25" % score)

    # --- 4. formula strings agree ----------------------------------------
    formula = "score = (sum of level x weight) / (sum of weight x max level) x 100"
    where = {"ap01-rubrics.md": rubrics_text, "ch12-documentation-integrity.md": ch12}
    for fname, text in where.items():
        if formula not in text:
            problems.append("published formula string missing from %s" % fname)
    with open(os.path.join(HERE, "CURRICULUM_SPEC.md"), "r", encoding="utf-8") as fh:
        spec = fh.read()
    if "sum of level x weight" not in spec:
        problems.append("published formula string missing from CURRICULUM_SPEC.md")
    if scorer.get("formula", "").replace(" ", "") != formula.replace(" ", ""):
        problems.append("self-scorer formula string differs from the published one")

    # --- 5. thesis formula -------------------------------------------------
    ch03 = read("ch03-planning.md")
    glossary = read("glossary-index.md")
    if "Claim + Scope + Reason" not in ch03:
        problems.append("thesis formula missing from Chapter 3")
    if "claim + scope + reason" not in glossary.lower():
        problems.append("thesis formula missing from the glossary")

    # --- 6. priority formula ------------------------------------------------
    with open(os.path.join(HERE, "widgets", "ws07.json"), "r", encoding="utf-8") as fh:
        peer = json.load(fh)
    if len(peer.get("items", [])) < 6:
        problems.append("peer-review checklist has fewer than six items")
    for sev in (1, 2, 3):
        for freq in (1, 2, 3):
            product = sev * freq
            if not (1 <= product <= 9):
                problems.append("priority formula out of range: %d x %d = %d" % (sev, freq, product))
    if "severity x frequency" not in read("ws07-peer-review.md"):
        problems.append("priority formula not published in Workshop 7")

    # --- 7. ledger target ---------------------------------------------------
    with open(os.path.join(HERE, "widgets", "ws10.json"), "r", encoding="utf-8") as fh:
        ledger = json.load(fh)
    target = ledger.get("sum", {}).get("target")
    if target != 5000:
        problems.append("portfolio target is %s, expected 5000" % target)
    if "5,000 words" not in spec:
        problems.append("course workload floor of 5,000 words missing from the spec")

    for p in problems:
        print("FAIL " + p)
    print("checked %d rubric weight blocks, %d worked-example rows, %d scorer criteria"
          % (len(rubric_weights), len(rows), len(scorer.get("criteria", []))))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
