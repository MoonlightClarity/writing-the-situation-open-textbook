# QA revision report

Date: 2026-12-27. Scope: the delivered book in the parent folder
(`Writing the Situation.html` and its byte-identical `index.html`).

## What was checked

| Layer | Method | Result |
| --- | --- | --- |
| Figures | `figures.py` regenerates 15 SVGs; `check_svg.py` measures label and canvas overflow | 15 figures, 0 problems |
| Build | `make_html.py` compiles `source/order.json`, `source/content/*.md`, `source/widgets/*.json`, `source/figures/*.svg` | 570,276 bytes, 32 sections, 42 widgets, 298 search entries |
| Structure | `audit.py` | order, SLO coverage, cross-references and name consistency all PASS |
| Claims | `audit_claims.py` (new this revision) | every number in the prose matches the artifact it describes |
| Widgets | `audit_widgets.py` (new this revision) | 42 widget files, 8 widget types, 42 referenced slugs, no orphans |
| HTML | `qa_html.py` | 584 unique ids, 15 inline SVG figures, 2 scripts, 0 network or AI patterns, index parity `b546c69c5f4e180c` |
| Formulas | `verify_formulas.py` | 11 rubric weight blocks, 6 worked-example rows, 6 scorer criteria; the R10 example recomputes to 71.25 |
| Links | `verify_links.py` | 30 confirmed, 0 blocked, 0 dead |
| Browser | Chromium in the BLACKICE contained browser, served over `http://127.0.0.1` | see the browser section below |

## Defects found and fixed

1. **Counts that did not match the data.** Eleven drill and workshop descriptions
   promised item counts the widget data did not have (ch01-check through ch08-check,
   ch11-check, ch12-check, ws05-check), one worksheet said "six fields" where it has
   seven, one appendix promised "four short passages" over one passage, and Chapter 4
   referred to "four labeled fields" where the activity has three labeled boxes.
2. **The portfolio workshop embedded the same form twice** on one page; the second
   instance is now a pointer to the first.
3. **The assessment table contradicted its own claim.** Appendix E claimed roughly 70%
   of the grade sat on the composing process while the table put 45% there. The weights
   are now 35/15/10/10/10/15/5, exactly 70%.
4. **The front matter omitted published counts** ("Four units", the resource count).
5. **Two chapters wore the wrong drill.** Chapters 13 and 14 each closed with the
   Chapter 7 style drill while the narrative and public-genre drills written for them
   sat unused in `source/widgets/`. Each chapter now ends with its own comprehension
   check, and `audit_widgets.py` now fails the build on an orphaned widget.
6. **The rubric scored something it never taught.** R10 had no criterion for whether
   the conclusion followed from the premises; it now carries **Validity of the
   inference** (weight 20), with the worked example and the self-scorer recomputed to
   285 / (100 x 4) x 100 = 71.25.
7. **The README carried stale figures** (byte count, parity hash, activity count).

Two new gates now block these classes from returning: `audit_claims.py` (numbers vs.
data) and `audit_widgets.py` (widget structure, wiring and orphans).

## Scroll behaviour

The book no longer animates any internal jump:

- `source/assets_style.css` sets `html{scroll-behavior:auto}`, and no `smooth` value
  appears anywhere in the delivered file.
- `source/assets_script.js` intercepts clicks on internal anchors (Contents entries,
  chapter "Next:" links, search results, cross-references), scrolls with
  `behavior: "instant"`, and updates the URL with `history.pushState`. `instant`
  overrides a browser-level smooth-scrolling preference as well as the stylesheet.

Browser evidence: in the delivered build, the frame captured immediately after clicking
the Contents entry "Argument and Persuasion" already shows Chapter 10; the same
capture in the pre-fix build still showed the previous position. The in-chapter link
to Chapter 11 behaves the same way, and the Back button returns to `#ch10` with the
scroll position intact.

## Epistemic rigor

The difference between an internally consistent argument and a valid one is taught in
five places, not mentioned once:

- **Chapter 10, 10.2 "Consistent is not the same as valid"** - consistency (a property
  of the writing) against validity (a property of the inference) against soundness;
  the converse error, unsoundness, question-begging, and a table that names each
  failure precisely, with the warning that most flaws in academic prose are
  overgeneralization rather than formal invalidity.
- **Chapter 10, 10.8 "A five-step validity check you can run on any argument"** -
  premise-conclusion form, check the premises, test the inference, find the hidden
  warrant, compare the conclusion to the evidence, plus five repair moves.
- **Figure fig-15** maps consistency against validity in four quadrants.
- **The drill `ch10-rigor`** asks students to diagnose six arguments: consistent but
  invalid, valid but unsound, overgeneralized, question-begging, equivocating, sound.
- **Rubric R10** now scores "Validity of the inference", and the glossary defines
  consistency, validity, soundness, inference, overgeneralization, question-begging and
  equivocation. SLO-13 threads the outcome through the spec, the chapter, the drill,
  the rubric, the instructor resources and the front matter.

## Browser verification

Drills far down the single-page book cannot be reached by control reference from the
contained browser, whose accessibility snapshot stops at roughly 300 controls. Each
drill was therefore exercised through a harness built from the delivered file itself:
`python source/tests/make_rigor_harness.py <widget-slug>` writes
`source/tests/rigor_test.html`, which reuses the book's own widget markup, widget
data, stylesheet and script.

- `ch10-rigor`: "Consistent but invalid" -> *Correct. The inference runs backwards:
  Nadia could use the clinic stop by bus and a different route home...*; "Valid" ->
  *Not quite. The conclusion is assumed in a premise, so the argument proves nothing.
  The repair is independent evidence, not a restatement.*
- `ch13-check` -> *Correct. A narrative is a sequence shaped by an idea; a diary entry
  is a sequence without one.*
- `ch14-check` -> *Correct. One request, up front, makes the reply easy.*
- `source/tests/interaction_test.html` (mc, form, scorer): *Not quite. This is the
  authored explanation.*; *Write at least 10 words (you have 2).*; *Score: 85.0 out of
  100 (sum of level x weight = 340; sum of weight x max level = 400).* with *Highest-
  leverage revision target: Claim - one level there adds 60 points.*

## Unchanged invariants

- One self-contained HTML5 file; `index.html` is byte-identical (SHA-256
  `b546c69c5f4e180c` for both).
- Zero runtime network calls, no API keys, no analytics, no chat or AI widgets.
- No auto-grading of prose; feedback is authored, deterministic or rubric self-scoring.
- Apache-2.0 (`LICENSE`), credited to Minimax 3.1 Flash through BLACKICE.

## Reproducing

```
cd source
python figures.py && python check_svg.py && python make_html.py
python audit.py && python audit_claims.py && python audit_widgets.py
python qa_html.py && python verify_formulas.py && python verify_links.py
```

Every gate exits 0 on the delivered files.