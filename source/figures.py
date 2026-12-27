"""Generates the book's instructional figures as standalone SVG files.

Run:  python source/figures.py
Output: source/figures/<slug>.svg  (one file per figure, ids namespaced per slug)
"""

from __future__ import annotations

import math
import os

from fig_lib import (
    ACCENT, ACCENT2, INK, MUTED, PAPER, SOFT, SOFT2,
    circle, escape, label, line, node, poly, rect, svg_close, svg_open, text_block, wrap,
)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")


def write(slug: str, parts: list) -> str:
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, slug + ".svg")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(parts) + "\n")
    return path


def fig_process():
    ns = "fig-process"
    W, H = 780, 330
    p = [svg_open(W, H, ns, "The recursive writing process",
                  "Five stages in a chain: discovery, planning, drafting, revising, and editing, "
                  "with a dashed return arrow running from editing back to discovery.")]
    names = ["Discovery", "Planning", "Drafting", "Revising", "Editing"]
    x = 26
    for i, name in enumerate(names):
        p.append(node(x, 70, 132, 58, ns, "n%d" % i, name, size=14))
        if i < len(names) - 1:
            p.append(line(x + 134, 99, x + 150, 99, ns, "a%d" % i, arrow=True))
        x += 152
    p.append(poly([(676, 132), (676, 214), (92, 214), (92, 132)], ns, "back", color=ACCENT2, dashed=True, arrow=True))
    p.append(text_block(384, 206, 300, ["return: a later stage sends you back"], ns, size=12, color=ACCENT2, tight=True))
    p.append(label(26, 268, "The arrow runs both ways: revising commonly returns you to discovery or planning.", ns))
    p.append(label(26, 292, "Publication follows editing; it is a separate decision, not part of the loop.", ns))
    p.append(svg_close())
    return p


def fig_rhet():
    ns = "fig-rhet"
    W, H = 780, 470
    p = [svg_open(W, H, ns, "The five elements of a rhetorical situation",
                  "A central circle labelled the writing task, connected to five surrounding boxes: "
                  "purpose, audience, context, genre, and voice.")]
    cx, cy = 390, 235
    items = [("Purpose", "what it must do"), ("Audience", "who reads it"), ("Context", "where and when"),
             ("Genre", "what it promises"), ("Voice", "how it speaks")]
    positions = [(cx, 62), (cx + 250, 165), (cx + 170, 395), (cx - 170, 395), (cx - 250, 165)]
    for i, (title, sub) in enumerate(items):
        x, y = positions[i]
        p.append(line(cx, cy, x, y + 30, ns, "l%d" % i, color=MUTED, sw=1.5, dashed=True))
    for i, (title, sub) in enumerate(items):
        x, y = positions[i]
        p.append(node(x - 105, y, 210, 62, ns, "e%d" % i, title, sub=sub, size=16))
    p.append(circle(cx, cy, 74, ns, "core", fill=SOFT2, stroke=ACCENT2))
    p.append(text_block(cx, cy - 10, 130, ["The", "writing", "task"], ns, size=15, bold=True))
    p.append(label(24, 452, "Change any element and the appropriate writing changes with it.", ns))
    p.append(svg_close())
    return p


def fig_thesis():
    ns = "fig-thesis"
    W, H = 780, 400
    p = [svg_open(W, H, ns, "Thesis anatomy",
                  "A thesis statement built from three parts: a claim, a scope, and a reason, "
                  "with the question each part answers written beneath it.")]
    p.append(node(160, 40, 460, 62, ns, "top", "THESIS STATEMENT"))
    parts = [("Claim", "What are you arguing?"), ("Scope", "For whom, under what conditions?"),
             ("Reason", "Why does it matter?")]
    xs = [55, 290, 525]
    for i, (title, q) in enumerate(parts):
        p.append(line(390, 102, xs[i] + 115, 168, ns, "d%d" % i, color=MUTED, sw=1.5, dashed=True))
        p.append(node(xs[i], 168, 200, 58, ns, "p%d" % i, title))
        p.append(text_block(xs[i] + 100, 248, 200, wrap(q, 12, 200), ns, size=12, color=MUTED))
        if i < 2:
            p.append(text_block(xs[i] + 215, 205, 30, ["+"], ns, size=20, bold=True, color=MUTED))
    p.append(rect(120, 310, 540, 56, ns, "eq", fill=SOFT2, stroke=ACCENT2))
    p.append(text_block(390, 332, 500, ["T  =  Claim  +  Scope  +  Reason"], ns, size=17, bold=True))
    p.append(label(24, 388, "A thesis without a reason is a promise the essay has not yet kept.", ns))
    p.append(svg_close())
    return p


def fig_patterns():
    ns = "fig-patterns"
    W, H = 780, 560
    p = [svg_open(W, H, ns, "Patterns of organization",
                  "Six patterns of organization, each shown as a name, the question it answers, "
                  "and a short sequence of boxes illustrating its order.")]
    rows = [
        ("Cause and effect", "What caused this, and what follows?", ["Cause", "Effect"]),
        ("Compare and contrast", "How are these alike, and how do they differ?", ["Item A", "Item B"]),
        ("Problem and solution", "What is broken, and what fixes it?", ["Problem", "Solution"]),
        ("Chronological", "What happened in what order?", ["First", "Then", "Finally"]),
        ("Spatial", "What is where?", ["Near", "Middle", "Far"]),
        ("General to specific", "What is the big picture, then the detail?", ["General", "Specific"]),
    ]
    y = 24
    for i, (name, q, seq) in enumerate(rows):
        p.append(rect(24, y, 210, 62, ns, "r%d" % i, fill=SOFT, stroke=ACCENT))
        p.append(text_block(129, y + 16, 190, wrap(name, 14, 190, True), ns, size=14, bold=True))
        p.append(text_block(129, y + 46, 190, wrap(q, 11, 190), ns, size=11, color=MUTED))
        x = 268
        for j, item in enumerate(seq):
            p.append(rect(x, y + 12, 120, 38, ns, "b%d_%d" % (i, j), fill=PAPER, stroke=ACCENT, rx=8))
            p.append(text_block(x + 60, y + 37, 108, item, ns, size=12, bold=True))
            if j:
                p.append(line(x - 34, y + 31, x - 6, y + 31, ns, "a%d_%d" % (i, j), arrow=True))
            x += 158
        y += 88
    p.append(svg_close())
    return p


def fig_para():
    ns = "fig-para"
    W, H = 780, 400
    p = [svg_open(W, H, ns, "The anatomy of a developed paragraph",
                  "Four stacked bands: a topic sentence that controls, support that bears on the claim, "
                  "explanation of what the support means, and a link to the next paragraph.")]
    bands = [
        ("1. Topic sentence", "The controlling idea, stated as a claim a reader could disagree with.", SOFT),
        ("2. Support", "Evidence, example, quotation, or reasoning that bears on the claim.", PAPER),
        ("3. Explanation", "Your analysis of what the support means. The part most often skipped.", SOFT2),
        ("4. Link", "The sentence that carries this paragraph into the next one.", PAPER),
    ]
    y = 30
    for i, (title, desc, fill) in enumerate(bands):
        p.append(rect(40, y, 700, 68, ns, "band%d" % i, fill=fill, stroke=ACCENT))
        p.append(text_block(90, y + 26, 620, [title], ns, size=15, bold=True, anchor="start"))
        p.append(text_block(90, y + 50, 620, wrap(desc, 12, 620), ns, size=12, color=MUTED, anchor="start"))
        y += 80
    p.append(label(24, 380, "Read the bands in order each time you revise a paragraph.", ns))
    p.append(svg_close())
    return p


def fig_arg():
    ns = "fig-arg"
    W, H = 780, 430
    p = [svg_open(W, H, ns, "The parts of an argument",
                  "A claim supported by evidence through a warrant, with a qualifier limiting the claim "
                  "and a counterargument met by a rebuttal.")]
    p.append(node(280, 26, 220, 58, ns, "claim", "CLAIM"))
    p.append(node(60, 300, 200, 58, ns, "ev", "EVIDENCE"))
    p.append(node(300, 160, 180, 58, ns, "w", "WARRANT", fill=SOFT2, stroke=ACCENT2, sub="the bridge"))
    p.append(node(520, 300, 200, 58, ns, "counter", "COUNTERARGUMENT", fill=PAPER, stroke=ACCENT2))
    p.append(line(190, 300, 340, 218, ns, "e2w", arrow=True))
    p.append(line(390, 160, 390, 84, ns, "w2c", arrow=True))
    p.append(label(196, 262, "supports", ns, size=12, color=MUTED))
    p.append(label(404, 132, "makes the evidence relevant", ns, size=12, color=MUTED))
    p.append(node(520, 120, 200, 58, ns, "q", "QUALIFIER", fill=PAPER, stroke=ACCENT, sub="limits the claim"))
    p.append(line(500, 149, 520, 149, ns, "c2q", color=MUTED, sw=1.5, dashed=True))
    p.append(line(620, 300, 620, 178, ns, "c2r", color=ACCENT2, dashed=True))
    p.append(text_block(640, 250, 130, ["rebuttal"], ns, size=12, color=ACCENT2, anchor="start"))
    p.append(label(24, 412, "Most weak arguments are missing warrants, not missing evidence.", ns))
    p.append(svg_close())
    return p


def fig_map():
    ns = "fig-map"
    W, H = 780, 400
    p = [svg_open(W, H, ns, "An argument map",
                  "A central claim branching into three subclaims, each supported by evidence, "
                  "with the reason for each branch written beside it.")]
    p.append(node(280, 22, 220, 56, ns, "root", "CENTRAL CLAIM"))
    subs = [("Subclaim 1", "because reason 1"), ("Subclaim 2", "because reason 2"), ("Subclaim 3", "because reason 3")]
    xs = [40, 290, 540]
    for i, (t, s) in enumerate(subs):
        p.append(line(390, 78, xs[i] + 100, 140, ns, "b%d" % i, color=MUTED, sw=1.5, dashed=True))
        p.append(node(xs[i], 140, 200, 54, ns, "s%d" % i, t, sub=s))
        p.append(rect(xs[i] + 20, 250, 160, 52, ns, "e%d" % i, fill=PAPER, stroke=ACCENT, rx=8))
        p.append(text_block(xs[i] + 100, 282, 150, ["evidence"], ns, size=12, bold=True))
        p.append(line(xs[i] + 100, 194, xs[i] + 100, 250, ns, "s2e%d" % i, arrow=True))
    p.append(label(24, 348, "A branch with no evidence is a hope; a branch with evidence but no reason is an assertion.", ns))
    p.append(label(24, 376, "Write the reason on the branch, not in your head.", ns))
    p.append(svg_close())
    return p


def fig_bound():
    ns = "fig-bound"
    W, H = 780, 500
    p = [svg_open(W, H, ns, "Sentence boundary decision tree",
                  "A decision tree: check for a subject, then a verb, then a complete thought; "
                  "failures lead to repairs for fragments, run-ons, and comma splices.")]
    p.append(node(300, 18, 180, 46, ns, "start", "Read the sentence"))
    p.append(node(280, 100, 220, 46, ns, "d1", "Is there a subject?"))
    p.append(line(390, 64, 390, 100, ns, "l1", arrow=True))
    p.append(node(280, 180, 220, 46, ns, "d2", "Is there a verb?"))
    p.append(line(390, 146, 390, 180, ns, "l2", arrow=True))
    p.append(node(280, 260, 220, 46, ns, "d3", "Complete thought?"))
    p.append(line(390, 226, 390, 260, ns, "l3", arrow=True))
    p.append(node(280, 340, 220, 46, ns, "ok", "A complete sentence", fill=SOFT2, stroke=ACCENT2))
    p.append(line(390, 306, 390, 340, ns, "l4", arrow=True))
    p.append(label(400, 330, "yes", ns, size=12, color=MUTED))
    p.append(node(520, 100, 220, 46, ns, "f1", "FRAGMENT", fill=PAPER, stroke=ACCENT2))
    p.append(node(520, 180, 220, 46, ns, "f2", "RUN-ON", fill=PAPER, stroke=ACCENT2))
    p.append(node(520, 260, 220, 46, ns, "f3", "COMMA SPLICE", fill=PAPER, stroke=ACCENT2))
    p.append(line(500, 123, 520, 123, ns, "b1", color=ACCENT2, dashed=True))
    p.append(line(500, 123, 500, 203, ns, "b1b", color=ACCENT2, dashed=True))
    p.append(line(500, 203, 520, 203, ns, "b2", color=ACCENT2, dashed=True))
    p.append(line(500, 203, 500, 283, ns, "b2b", color=ACCENT2, dashed=True))
    p.append(line(500, 283, 520, 283, ns, "b3", color=ACCENT2, dashed=True))
    p.append(text_block(660, 200, 110, ["no"], ns, size=12, color=ACCENT2))
    p.append(label(24, 430, "Repair a fragment by supplying what is missing or attaching it to its sentence.", ns))
    p.append(label(24, 458, "Repair a run-on or a splice by choosing the relationship: contrast, cause, addition, or specification.", ns))
    p.append(label(24, 486, "Repair a splice with a semicolon, a coordinator, a subordinator, or a colon.", ns))
    p.append(svg_close())
    return p


def fig_edits():
    ns = "fig-edits"
    W, H = 780, 360
    p = [svg_open(W, H, ns, "Four editing passes",
                  "Four passes in order: argument, structure, paragraphs, and sentences and words, "
                  "each with the question it asks and the problems it ignores.")]
    rows = [("1. Argument", "Does everything serve the claim?", "style, commas"),
            ("2. Structure", "Do the parts arrive in a workable order?", "word choice"),
            ("3. Paragraphs", "Does each paragraph control and develop?", "spelling"),
            ("4. Sentences and words", "Is every sentence clear and correct?", "nothing — you are done")]
    y = 24
    for i, (name, asks, ignores) in enumerate(rows):
        p.append(rect(24, y, 250, 60, ns, "p%d" % i, fill=SOFT, stroke=ACCENT))
        p.append(text_block(149, y + 34, 226, wrap(name, 14, 226, True), ns, size=14, bold=True))
        p.append(rect(292, y, 290, 60, ns, "q%d" % i, fill=PAPER, stroke=ACCENT, rx=8))
        p.append(text_block(437, y + 34, 270, wrap(asks, 12, 270), ns, size=12))
        p.append(rect(600, y, 156, 60, ns, "i%d" % i, fill=SOFT2, stroke=ACCENT2, rx=8))
        p.append(text_block(678, y + 26, 140, ["ignores"], ns, size=11, color=ACCENT2))
        p.append(text_block(678, y + 46, 140, wrap(ignores, 11, 140), ns, size=11, color=MUTED))
        y += 74
    p.append(svg_close())
    return p


def fig_dict():
    ns = "fig-dict"
    W, H = 780, 400
    p = [svg_open(W, H, ns, "The diction ladder",
                  "Five rungs from concrete and precise at the bottom to abstract and vague at the top, "
                  "with the movement an academic paragraph usually makes.")]
    rungs = [("concrete and precise", 160), ("concrete", 300), ("general", 440),
             ("abstract", 580), ("abstract and vague", 720)]
    y = 300
    for i, (t, w) in enumerate(rungs):
        x = 30 + (720 - w) / 2
        fill = SOFT2 if i == 0 else (SOFT if i < 3 else PAPER)
        p.append(rect(x, y, w, 34, ns, "r%d" % i, fill=fill, stroke=ACCENT, rx=6))
        p.append(text_block(x + w / 2, y + 22, w - 20, t, ns, size=13, bold=(i == 0)))
        y -= 56
    p.append(label(30, 372, "Climb deliberately for the pattern, then come back down for the example.", ns))
    p.append(svg_close())
    return p


def fig_sources():
    ns = "fig-sources"
    W, H = 780, 420
    p = [svg_open(W, H, ns, "Source types and lateral reading",
                  "A three-level pyramid: tertiary sources such as encyclopedias at the top, secondary "
                  "interpretation in the middle, and primary evidence at the base, with a panel on "
                  "lateral reading away from the source.")]
    levels = [("TERTIARY", "indexes and summarizes", 300, 60),
              ("SECONDARY", "interprets primary sources", 460, 60),
              ("PRIMARY", "the original evidence", 620, 60)]
    y = 60
    for i, (t, sub, w, h) in enumerate(levels):
        x = 60 + (620 - w) / 2
        p.append(rect(x, y, w, h, ns, "l%d" % i, fill=(SOFT2 if i == 2 else SOFT), stroke=ACCENT))
        p.append(text_block(x + w / 2, y + 24, w - 20, t, ns, size=14, bold=True))
        p.append(text_block(x + w / 2, y + 45, w - 20, sub, ns, size=11, color=MUTED))
        y += 70
    p.append(rect(470, 60, 280, 220, ns, "panel", fill=PAPER, stroke=ACCENT2))
    p.append(text_block(610, 90, 250, ["LATERAL READING"], ns, size=14, bold=True, color=ACCENT2))
    for i, t in enumerate(["Who publishes this?", "Who funds it?", "What else have they published?",
                           "What do others say about it?"]):
        p.append(text_block(488, 122 + i * 26, 250, ["-  " + t], ns, size=12, color=INK, anchor="start", tight=True))
    p.append(line(470, 170, 400, 170, ns, "lat", color=ACCENT2, dashed=True, arrow=True))
    p.append(label(24, 340, "A source is judged for fitness for a purpose, not for how official it looks.", ns))
    p.append(label(24, 368, "Check the source itself before you check what the source says.", ns))
    p.append(svg_close())
    return p


def fig_matrix():
    ns = "fig-matrix"
    W, H = 780, 430
    p = [svg_open(W, H, ns, "The synthesis matrix",
                  "A grid with sources as columns and three analytical rows: what a source shows, "
                  "what it does not show, and how it relates to the others.")]
    x0, y0 = 40, 60
    cw, rh = 170, 96
    cols = ["Source A", "Source B", "Source C"]
    for j, c in enumerate(cols):
        x = x0 + 150 + j * cw
        p.append(rect(x, y0, cw - 12, 44, ns, "h%d" % j, fill=SOFT, stroke=ACCENT, rx=6))
        p.append(text_block(x + (cw - 12) / 2, y0 + 28, cw - 32, c, ns, size=13, bold=True))
    rows = ["What it shows", "What it does not show", "How it relates"]
    for i, r in enumerate(rows):
        y = y0 + 60 + i * rh
        p.append(rect(x0, y, 140, rh - 12, ns, "r%d" % i, fill=SOFT2, stroke=ACCENT2, rx=6))
        p.append(text_block(x0 + 70, y + 42, 124, wrap(r, 12, 124, True), ns, size=12, bold=True))
        for j in range(3):
            x = x0 + 150 + j * cw
            p.append(rect(x, y, cw - 12, rh - 12, ns, "c%d_%d" % (i, j), fill=PAPER, stroke=ACCENT, rx=6))
            p.append(text_block(x + (cw - 12) / 2, y + 40, cw - 32, ["note here"], ns, size=11, color=MUTED))
    p.append(label(24, 412, "Reading across a row produces the synthesis: the relationship no single source states.", ns))
    p.append(svg_close())
    return p


def fig_doc():
    ns = "fig-doc"
    W, H = 780, 330
    p = [svg_open(W, H, ns, "The documentation workflow",
                  "Four steps in sequence: take a note, copy the quotation exactly, integrate it into "
                  "your own sentence, and cite it, with a loop back to the source.")]
    steps = ["1. Take a note", "2. Copy the quotation", "3. Integrate it", "4. Cite it"]
    x = 30
    for i, t in enumerate(steps):
        p.append(node(x, 90, 160, 60, ns, "s%d" % i, t, fill=(SOFT if i % 2 == 0 else PAPER)))
        if i < 3:
            p.append(line(x + 162, 120, x + 182, 120, ns, "a%d" % i, arrow=True))
        x += 186
    p.append(poly([(660, 156), (660, 250), (110, 250), (110, 156)], ns, "loop", color=ACCENT2, dashed=True, arrow=True))
    p.append(text_block(385, 240, 300, ["if you cannot find the passage, go back to the source"], ns, size=12, color=ACCENT2))
    p.append(label(24, 300, "Citation is the last step, not the first: cite what you have verified.", ns))
    p.append(svg_close())
    return p


def fig_genre():
    ns = "fig-genre"
    W, H = 780, 430
    p = [svg_open(W, H, ns, "A map of genres by purpose and audience",
                  "A two-by-two grid with purpose on the vertical axis and audience on the horizontal "
                  "axis, placing typical genres in each cell.")]
    x0, y0, cw, ch = 120, 50, 300, 150
    p.append(text_block(390, 30, 620, ["Purpose"], ns, size=14, bold=True, tight=True))
    cells = [
        (0, 0, ["explain to a general reader", "news feature, explainer", "public service article"]),
        (1, 0, ["argue to a general reader", "op-ed, letter to the editor", "blog commentary"]),
        (0, 1, ["explain to a specialist", "textbook chapter", "report, documentation page"]),
        (1, 1, ["argue to a specialist", "research article", "policy memo, review"]),
    ]
    for cx, cy, lines in cells:
        x = x0 + cx * cw
        y = y0 + cy * ch
        p.append(rect(x, y, cw - 14, ch - 14, ns, "c%d_%d" % (cx, cy), fill=(SOFT if cy == 0 else SOFT2), stroke=ACCENT))
        p.append(text_block(x + (cw - 14) / 2, y + 30, cw - 40, [lines[0]], ns, size=13, bold=True))
        p.append(text_block(x + (cw - 14) / 2, y + 62, cw - 40, wrap(lines[1], 11, cw - 40), ns, size=11, color=MUTED))
        p.append(text_block(x + (cw - 14) / 2, y + 92, cw - 40, wrap(lines[2], 11, cw - 40), ns, size=11, color=MUTED))
    p.append(label(20, 150, "INFORM", ns, size=13, bold=True, color=MUTED))
    p.append(label(20, 300, "ARGUE", ns, size=13, bold=True, color=MUTED))
    p.append(text_block(270, 410, 300, ["general public"], ns, size=13, bold=True, color=MUTED))
    p.append(text_block(570, 410, 300, ["specialist reader"], ns, size=13, bold=True, color=MUTED))
    p.append(svg_close())
    return p


def fig_rigor():
    ns = "fig-rigor"
    W, H = 780, 420
    p = [svg_open(W, H, ns, "Consistency and validity",
                  "A two-by-two grid with consistency across the top and validity down the side, showing that "
                  "an argument can be internally consistent and still invalid, which is where most polished "
                  "student essays land.")]
    cells = [
        (140, 60, "Sound argument", "The premises are true and the conclusion follows from them.", SOFT),
        (450, 60, "Valid but inconsistent", "Rare: the inference works even though the writing is tangled.", PAPER),
        (140, 205, "The trap", "Consistent and invalid: reads perfectly, reasons backwards.", SOFT2),
        (450, 205, "Broken in both ways", "Readers notice this one, and they say so.", PAPER),
    ]
    for i, (x, y, title, desc, fill) in enumerate(cells):
        stroke = ACCENT2 if i == 2 else ACCENT
        p.append(rect(x, y, 290, 135, ns, "c%d" % i, fill=fill, stroke=stroke))
        p.append(text_block(x + 145, y + 48, 250, [title], ns, size=14, bold=True, color=stroke))
        p.append(text_block(x + 145, y + 78, 250, wrap(desc, 12, 250), ns, size=12, color=INK))
    p.append(label(285, 46, "Consistent", ns, size=13, bold=True, color=MUTED, anchor="middle"))
    p.append(label(595, 46, "Inconsistent", ns, size=13, bold=True, color=MUTED, anchor="middle"))
    p.append(label(128, 120, "Valid", ns, size=13, bold=True, color=MUTED, anchor="end"))
    p.append(label(128, 300, "Invalid", ns, size=13, bold=True, color=MUTED, anchor="end"))
    p.append(label(30, 382, "Consistency is a property of the writing. Validity is a property of the inference.",
                   ns, size=13, bold=True, color=ACCENT2))
    p.append(label(30, 404, "Most polished student essays land in the trap, because consistency feels like proof.",
                   ns, size=13, color=MUTED))
    p.append(svg_close())
    return p


FIGURES = {
    "fig-01": fig_process,
    "fig-02": fig_rhet,
    "fig-03": fig_thesis,
    "fig-04": fig_patterns,
    "fig-05": fig_para,
    "fig-06": fig_arg,
    "fig-07": fig_map,
    "fig-08": fig_bound,
    "fig-09": fig_edits,
    "fig-10": fig_dict,
    "fig-11": fig_sources,
    "fig-12": fig_matrix,
    "fig-13": fig_doc,
    "fig-14": fig_genre,
    "fig-15": fig_rigor,
}


def main() -> int:
    for slug, fn in FIGURES.items():
        path = write(slug, fn())
        print("wrote", os.path.basename(path))
    print("figures:", len(FIGURES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
