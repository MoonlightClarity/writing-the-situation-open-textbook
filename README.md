# Writing the Situation — An Interactive English Composition I Textbook

**An open-access, zero-cost, HTML5-first textbook and interactive workbook for a first-year composition course.**

Written, illustrated, and assembled by **Minimax 3.1 Flash through BLACKICE**. Licensed under the **Apache License 2.0** (see `LICENSE`).

**[Read the interactive textbook online (GitHub Pages)](https://moonlightclarity.github.io/writing-the-situation-open-textbook/)** · **[Browse source & LMS exports](https://github.com/MoonlightClarity/writing-the-situation-open-textbook)** · **[Built with BLACKICE](https://github.com/MoonlightClarity/BLACKICE)**

---

## What this is

Most Composition I readers are told to write. This one starts by teaching students to *see* the writing situation — who is reading, what they already believe, what the genre owes them, and what their sentences are actually doing — and then gives them a place to do the work.

The book is one self-contained HTML file. It runs from a file system with no server, no account, no installation, and **no runtime network requests of any kind**. Student work is saved in the browser on the device, and nothing is ever transmitted.

## Contents

| Part | Sections | What it covers |
| --- | --- | --- |
| Front matter | 1 section | How to use the book, what each interactive feature does, learning outcomes, the fictional cast, license and credit |
| Unit 1 — Writing as a Process | ch01–ch05 | The rhetorical situation; invention and prewriting; thesis, outline, and patterns of organization; paragraph anatomy and drafting; revision, editing passes, and peer review |
| Unit 2 — Language and Style | ch06–ch08 | Sentence boundaries and structure; diction, tone, and clarity; agreement, pronouns, modifiers, and punctuation |
| Unit 3 — Ideas, Evidence, and Responsibility | ch09–ch12 | Exposition and analysis; argument, counterargument, and appeals; research and source evaluation; MLA documentation, plagiarism, and tool disclosure |
| Unit 4 — Genres and Public Situations | ch13–ch14 | Narrative and reflection; memos, emails, letters, op-eds, and posts |
| Workshops | ws01–ws10 | Ten labs, each producing a shippable artifact: situation memo, thesis, argument map, paragraph, sentence set, style pass, peer review, annotated bibliography, citation clinic, portfolio |
| Appendices | ap01–ap05 | Rubrics R1–R11 with the published scoring formula, grammar reference, editing checklists, annotated model passages, instructor course map and calendar |
| Reference | 2 sections | 30 verified open-access web resources (W01–W30), glossary, and index |

**42 interactive activities** (53 instances across the book): pre-authored multiple-choice drills with written explanations, a seeded invention-prompt generator, a matching drill, a sentence-combining drill, a click-to-tag passage annotator, a validity-diagnosis drill that separates consistent-but-invalid from valid-but-unsound, an analytic rubric self-scorer that computes a weighted percentage and names the highest-leverage revision target, a peer-review priority sorter, a portfolio word-count ledger, and eleven fillable worksheets with live word counts, per-field checks, and local autosave.

**15 instructional figures** are generated programmatically from measured TrueType font metrics, so no label can overflow its box.

## Quick start

Open **`index.html`** in any modern browser. That is the whole installation. For GitHub Pages, `index.html` is the site root; `Writing the Situation.html` is the same bytes under a readable filename.

- **Print / Export** at the foot of any section prints the page, or exports that section's completed worksheets as a Markdown file for upload to an LMS.
- **Search** the masthead field to jump to any heading; it matches 298 headings and topic snippets as you type. Anchor links jump instantly — the book uses no animated scrolling.
- Student work persists in the browser's local storage. It stays on the device, and it degrades gracefully — with storage disabled, every field still works and nothing breaks.

## Files

| File | Purpose |
| --- | --- |
| `Writing the Situation.html` | The book. Self-contained: inline CSS, inline SVG, inline JavaScript. 570,276 bytes. |
| `index.html` | Byte-identical copy for GitHub Pages (SHA-256 parity verified on every build). |
| `LICENSE` | Apache License 2.0, full text. |
| `README.md` | This file. |
| `source/` | The buildable source: Markdown content, widget data, figure generators, compiler, and QA gates. |
| `lms/` | Canvas and Moodle rubric CSVs generated from the same rubric data the book publishes. |

## Build from source

Requires Python 3.10+ and Pillow (used only for font metrics). No other dependencies.

```
cd source
python figures.py          # regenerate the 15 SVG figures into source/figures/
python check_svg.py        # fail on any label or canvas overflow
python make_html.py        # build the book + index.html + lms/ CSVs

python audit.py            # order, SLO coverage, cross-references, name consistency
python audit_claims.py      # every number the prose states must match the data it describes
python audit_widgets.py      # every widget file must match the contract its type implies
python qa_html.py          # HTML, accessibility, zero-network and hash-parity gate
python verify_formulas.py  # rubric weights, worked examples, published formulas
python verify_links.py     # live check of all 30 open-access resource URLs
```

Every gate must exit 0. `make_html.py` reads `source/order.json` for the canonical build order and `source/content/*.md` for the prose, `source/widgets/*.json` for the activities, and `source/figures/*.svg` for the diagrams.

## QA results

All gates were run against the delivered files after the final edit.

| Gate | What it proves | Result |
| --- | --- | --- |
| `check_svg.py` | 15 figures, no label or canvas overflow | **PASS** — 0 problems |
| `audit_order.py` | Every `source/content/*.md` file is in the build order | **PASS** — 0 orphans |
| `audit_slo.py` | Every SLO-1…SLO-13 is taught in a chapter and mapped in the instructor course map | **PASS** |
| `audit_refs.py` | 0 broken section, figure, widget, rubric, or W-resource references | **PASS** |
| `audit_names.py` | No spelling drift across the recurring cast and core terms | **PASS** |
| `audit_widgets.py` | Every widget file matches the contract its type implies: answer keys match the options offered, annotator keys cover every segment, matching pairs cover every row, scorer weights sum to 100, every widget file is used and every widget a chapter names exists | **PASS** — 42 widget files, 8 widget types |
| `audit_claims.py` | Every number the prose states matches the artifact it describes: activity counts against widget data, no activity rendered twice on a page, assessment weights that sum to 100 and support the stated process share, contiguous resource ids, and the counts published in the README and front matter | **PASS** |
| `qa_html.py` | Balanced tags, 584 unique ids, 0 broken anchors, 0 leftover directives, 0 network/AI patterns in executable scripts or resource tags, skip link, heading order, label bindings, SVG titles and descriptions, index.html hash parity | **PASS** — parity `b546c69c…` |
| `verify_formulas.py` | 11 rubric weight blocks each sum to 100; the Chapter 12 worked example recomputes to 71.25; the self-scorer reproduces the same figure | **PASS** |
| `verify_links.py` | 30 external URLs fetched live | **PASS** — 30 confirmed, 0 blocked, 0 dead |

Runtime verification in a real browser (Chromium via the BLACKICE contained browser, served over `http://127.0.0.1`):

- The page loads with the correct title; the engine renders all 42 activity interfaces into the DOM.
- Selecting a multiple-choice answer writes the authored explanation into the page.
- The form checker reports "Write at least 10 words (you have 2)" for a short answer.
- The rubric self-scorer computes `Score: 80.0 out of 100 (sum of level x weight = 320; sum of weight x max level = 400)` and identifies "Highest-leverage revision target: Evidence - one level there adds 80 points."
- The validity drill in Chapter 10 marks each of six arguments as valid, consistent-but-invalid, valid-but-unsound, overgeneralized, question-begging, or invalid, and explains why in each case.

This browser pass found and fixed a real defect in the scorer (a loop-variable capture that recorded the wrong level), which is why the verification is scripted as a test harness in `source/tests/interaction_test.html`. The full QA revision — every defect found, the gates that now block them, and the browser evidence — is written up in `source/QA_REPORT.md`. A second harness, `source/tests/rigor_test.html` (generated by `source/tests/make_rigor_harness.py <widget-slug>` from the delivered file itself), renders one widget in isolation with the book's own stylesheet, script and data, so any single drill can be exercised without scrolling the whole book.

## What the QA revision changed

The revision pass that produced this build fixed four classes of real defect, each now blocked by a gate:

- **Stated counts that did not match the data.** Nine drill descriptions promised item counts the data did not have ("Six quick questions" over a four-question drill, and similar), a worksheet said "six fields" where it had seven, and an appendix promised "four short passages" over one. `audit_claims.py` now compares every number in the prose against the artifact it describes, so the book cannot drift from its own data again.
- **A rubric that scored something it never taught.** R10 measured "Argument and Evidence" with no criterion for whether the conclusion followed from the premises. It now carries **Validity of the inference** (weight 20), with the worked example and the self-scorer recomputed to match: score = 285 / (100 x 4) x 100 = 71.25.
- **An assessment table that contradicted its own claim.** The instructor appendix claimed roughly 70% of the grade was attached to the composing process while the table put 45% there. The weights are now 35/15/10/10/10/15/5, which is exactly 70%, and the gate checks the claim against the table.
- **An activity rendered twice on one page.** The portfolio workshop embedded the same form twice; the second instance is now a pointer to the first.
- **Two chapters wearing the wrong drill.** Chapters 13 and 14 each closed with the Chapter 7 style drill, while the narrative and public-genre drills written for them sat unused in `source/widgets/`. Each chapter now ends with its own comprehension check, and the new `audit_widgets.py` gate fails the build if a widget file is orphaned or a widget violates the contract its type implies.

The revision also removed the animated scroll on every internal link. The stylesheet sets `html{scroll-behavior:auto}`, and the engine now intercepts clicks on internal anchors and scrolls with `behavior: "instant"`, which overrides a browser-level smooth-scrolling preference as well. Anchors, the Contents button, the chapter "Next" links, and the search results all jump in one step, which reads as a document rather than as a slideshow.

## Network and telemetry

**None.** The delivered HTML contains no `fetch`, no `XMLHttpRequest`, no `WebSocket`, no `EventSource`, no API keys, no login, and no external `<script src>`, `<link href>`, `<img src>`, or `<iframe src>` tags. `qa_html.py` fails the build if any of those patterns appear. The book makes zero runtime network calls and zero API calls, and therefore costs nothing to run at any scale.

Telemetry: none. There is no analytics, no error reporting, and no beacon. The only storage used is the browser's local storage on the reader's own device, and it can be cleared by the reader at any time.

## Accessibility

- Skip link to the main content; a visible focus outline on every interactive control.
- Heading levels run h1 → h2 → h3 → h4 with no skipped levels (checked automatically).
- Every text field, checkbox, radio, and select is bound to a visible `<label>`.
- Every inline figure carries a `<title>` and a `<desc>`, and every figure is explained in the surrounding prose.
- Drill feedback is written as text, not signaled by color alone; correct and incorrect states carry wording as well as color.
- A print stylesheet produces an ink-friendly document with the navigation and controls removed.

## Provenance and intellectual property

All prose, examples, drills, figures, datasets, rubrics, and case studies in this book are **original to this project**. No text, figure, or exercise was copied from any exemplar textbook.

The institutional syllabi and open-access exemplars listed in `source/CURRICULUM_SPEC.md` and `source/research/SOURCES.md` were read during design for **structural and pedagogical calibration only** (outcome coverage, pacing, chapter depth, exercise progression). They are not reproduced here. The documents they contain remain the property of their authors and publishers.

All people, places, documents, statistics, and cited sources that appear in the book are **fictional and were invented for teaching**, and the book says so the first time each one appears. Sources used in the citation exercises are labeled "fictional source written for this exercise" in the bibliography so that students can practice MLA citation honestly without attributing invented work to real scholars.

## Adapting the book

- **Add a section:** write `source/content/ch15-my-section.md`, add it to `source/order.json`, rebuild.
- **Change an activity:** edit the matching JSON in `source/widgets/`. Every drill's correct answers and explanations live there, so no quiz logic is hidden in code.
- **Change the rubric:** edit `source/content/ap01-rubrics.md` and `source/widgets/ap01-scorer.json` together; `verify_formulas.py` will check that the weights still sum to 100 and that the published example still computes.
- **Markdown dialect:** headings, lists, tables, blockquotes, code fences, links, and four block directives — `::: figure <slug>`, `::: widget <slug>`, `::: callout <kind> <title>`, and `::: hr`.

## Known limits

- The book teaches edited American English, because that is what most Composition I programs teach; it does not treat non-standard varieties as errors. Chapter 8 addresses this directly.
- Prose is never auto-graded. Feedback is authored static content, rubric self-scoring, or deterministic checks that look for structure — never for writing quality.
- No PDF is shipped. The deliverable is HTML5; a printable PDF can be produced from the verified HTML with a headless browser if a course requires one.
- Student work lives in one browser on one device. Clearing browsing data or moving to another device removes it, which is why the export control exists.

## Credit

**Written, illustrated, and assembled by Minimax 3.1 Flash through BLACKICE.**
Apache License 2.0 — see `LICENSE`.

## Conversation telemetry & build cost

Pulled directly from BLACKICE's local run logs (`8a1666b7-d2b2-42f2-a0e5-e44380dbe0b7`, 2026-12-27 UTC):

| Metric | Value |
| :--- | :--- |
| **Agent harness** | [BLACKICE](https://github.com/MoonlightClarity/BLACKICE) (`planningMode: off`, calibrated `open-textbook-html5` skill) |
| **Model** | **MiniMax 3.1 Flash** (`minimax-account::m:minimax:MiniMax-M3.1-Flash:v:thinking`, `effort: high`) |
| **Plan / Marginal cost** | **$22/month MiniMax subscription** ($0 extra API cost) |
| **Active execution time** | **64.07 min** total across 3 runs (33.35m Pass 1 + 29.68m Pass-2 QA & revision + 1.04m completion) |
| **Total billed tokens (`totalTokens`, incl. cache)** | **50,445,697** (`50.45M`) |
| **Reported output tokens** | **376,752** |
| **Reported uncached input tokens** | **1,101,009** |

Compared to the earlier uncalibrated PDF+HTML pilot ([`english-composition-1-open-textbook`](https://github.com/MoonlightClarity/english-composition-1-open-textbook): 165.6 min, 88.08M billed tokens, static workbook), the calibrated HTML5-first skill ran **2.6× faster** with **43% fewer billed tokens** while adding 5-syllabus / 5-exemplar operationalization, 42 interactive zero-network widgets, Canvas/Moodle rubric CSVs, and real-browser verification.
