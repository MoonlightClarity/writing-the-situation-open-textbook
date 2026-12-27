# BRIEFS.md — Blueprint for *Writing the Situation: An Interactive English Composition I Textbook*

This file locks the book's architecture before drafting. It is read by the compiler (source/make_html.py) and by source/audit_order.py, source/audit_slo.py, and source/audit_refs.py.

---

## 1. Case-study cast (original, fictional, labeled at first use)

All people, places, documents, and data below are invented for this textbook. Where a person, place, or document appears, the book says so the first time and repeats the label in the instructor appendix. No real person is depicted, and no real organization's private document is reproduced.

| Cast member | Role in the course arc | Recurring material |
| --- | --- | --- |
| **Nadia Okonkwo** | Nursing student, night-shift hospital aide, first-generation college student | Her grandmother's rice-stew recipe (a document she must transcribe for a public-memo assignment); her sleep logs; a course in which she must argue for better night-shift childcare |
| **Marcus Reyes** | Grocery-store manager and community-college transfer, writes for a campus newsletter | The **Route 14** bus line that serves the Rookery neighborhood; his store's schedule and the commute it dictates |
| **Priya Raman** | Student-teacher in a certification program, former classroom aide | The draft **Cell-Phone Policy** posted by the school district for public comment (a public document used for rhetorical analysis) |
| **Theo Lindqvist** | Part-time worker and commuter, anxious about prose and about money | His own attempts at emails and memos; the fare-change notice that reorganizes his week |
| **Dr. Alina Farkas** | Writing-center director; appears only as **the marginal voice** — the writer's notes in the margin of the sample documents | Her marginal comments model what a conference sounds like; she never appears "on stage" |

**Anchor document set** (fictional, labeled in the book):
1. *Route 14 rider survey, spring term* — a small data set with a stated sample (n = 62), used for writing from evidence.
2. *District Cell-Phone Policy, first reading (draft)* — a 900-word public document used for rhetorical analysis, audience mapping, and a counter-argument exercise.
3. *Rookery Community Clinic childcare proposal* — a one-page grant proposal used for genre comparison.
4. *Fictional sources for citation practice* — e.g., "Kowalski, M. (2024). Farewell to the 14 ..." — always labeled "fictional source written for this exercise."

**Cast consistency rules** (enforced by source/audit_names.py): one spelling for each name, one role description per character, one document title per document, and consistent pronouns. Marcus uses "they"; Nadia uses "she"; Priya uses "she"; Theo uses "he." The neighborhood is **the Rookery**; the bus route is **Route 14**; the campus is **Kestrel State University**; the writing center is the **Kestrel Writing Center**.

---

## 2. SLO map (every SLO -> chapters, labs, figures, rubrics)

| SLO | Chapters | Labs / workshops | Figures | Rubrics |
| --- | --- | --- | --- | --- |
| SLO-1 | ch01, ch14 | ws01, ws01-tag | fig-02, fig-14 | R1 |
| SLO-2 | ch02, ch03, ch04, ch05 | ws03, ws07, ch02-prompts | fig-01, fig-09 | R2 |
| SLO-3 | ch03, ch04 | ws02, ws02-thesis | fig-03 | R3 |
| SLO-4 | ch03, ch09, ch10 | ws03 | fig-04, fig-07 | R4 |
| SLO-5 | ch04, ch09 | ws04 | fig-05 | R5 |
| SLO-6 | ch06, ch08 | ws05, ws05-combine | fig-08 | R5, R11 |
| SLO-7 | ch07, ch14 | ws06, ws06-dict | fig-10 | R8 |
| SLO-8 | ch01, ch09, ch11, ch13 | ws08 | fig-11 | R9 |
| SLO-9 | ch11 | ws08, ws08-eval | fig-11, fig-12 | R9 |
| SLO-10 | ch11, ch12 | ws09, ws09-check | fig-13 | R10 |
| SLO-11 | ch09, ch10, ch13, ch14 | ws04, ws10 | fig-06, fig-14 | R7, R10 |
| SLO-12 | ch05, ch07, ch08, ap03 | ws07, ws07-checklist | fig-09 | R2, R6 |
| SLO-13 | ch10 | ch10-rigor | fig-15 | R10 |

Rubrics R1–R11 are defined in ap01 with explicit weights and level scales; R11 covers sentence-level control.

---

## 3. Chapter briefs

Each chapter carries: learning objectives (mapped to SLOs), a concept section, a worked example drawn from the cast, one live lab, a "Common mistakes and repairs" table, a short check-for-understanding drill, and pointers to the next chapter and to resources.

- **ch01 The Writing Situation.** Purpose, audience, context, genre, voice. Why "the assignment" is a situation, not a topic. Lab: ws01 (situation memo). Figure: fig-02.
- **ch02 Discovery.** Invention as a craft: questioning, freewriting, clustering, reading with a purpose. The reader's problem. Lab: ch02-prompts (seeded inquiry generator) + ws01 memo. Figure: fig-01.
- **ch03 Planning.** Thesis anatomy (Claim + Scope + Reason), outlines that carry reasons, patterns of organization. Lab: ws02 (thesis), ws03 (outline). Figures: fig-03, fig-04, fig-07.
- **ch04 Drafting.** Paragraph anatomy; focus, development, unity, coherence; transitions that carry logic; the difference between a draft and a transcription. Lab: ws04 (paragraph). Figure: fig-05.
- **ch05 Revision.** Revision as a separate kind of work from drafting; peer review as a genre; editing passes; the revision memo. Lab: ws07 (peer review). Figure: fig-09.
- **ch06 Sentence Boundaries and Structure.** Boundaries, clauses, fragments, run-ons, comma splices, parallelism. Lab: ws05 + ws05-combine. Figure: fig-08.
- **ch07 Words, Tone, and Clarity.** Diction ladder, wordiness, nominalization, sentence variety, cohesion devices. Lab: ws06 + ws06-dict. Figure: fig-10.
- **ch08 Grammar That Travels.** Agreement, pronoun reference, modifiers, the punctuation that carries meaning. Lab: ap02 self-test. No new figure; reuses fig-08.
- **ch09 Exposition and Analysis.** Description, definition, cause and effect, analysis vs. summary; the move from source to claim. Lab: ws04 extension. Figure: fig-14 partial.
- **ch10 Argument and Persuasion.** Claims, warrants, evidence; the difference between an internally consistent argument and a valid one (validity, soundness, overgeneralization, question-begging, equivocation); a five-step validity check; counterarguments, appeals, fallacies, concession. Labs: ws03 revised as argument map; ch10-rigor (validity diagnosis). Figures: fig-06, fig-15.
- **ch11 Research and Source Evaluation.** Search strategies, primary/secondary/tertiary, credibility checks, lateral reading, synthesis, annotation. Lab: ws08 + ws08-eval. Figures: fig-11, fig-12.
- **ch12 Documentation and Integrity.** MLA 9 in-text and works-cited forms, quoting, paraphrasing, plagiarism types, AI disclosure and integrity. Lab: ws09 + ws09-check. Figure: fig-13.
- **ch13 Narrative and Reflection.** Story shape in academic writing, scene and summary, reflective writing, the personal essay. Lab: ws10 (portfolio reflection). Figure: fig-05 reused for narrative paragraph.
- **ch14 Public, Workplace, and Digital Genres.** Memo, email, letter, op-ed, newsletter, and social posts; genre conventions, voice calibration, audience adaptation. Lab: ws10 (memo + email set). Figure: fig-14.

---

## 4. Workshop briefs (each produces a shippable artifact)

ws01 Rhetorical Situation Workshop (memo, R1) · ws02 Thesis Workshop (thesis + rationale, R3) · ws03 Argument Map and Outline Workshop (plan, R4) · ws04 Paragraph Workshop (paragraph, R5) · ws05 Sentence Workshop (revised sentences, R11) · ws06 Style Workshop (before/after, R8) · ws07 Peer Review Workshop (review memo, R6) · ws08 Research and Annotated Bibliography Workshop (annotated bibliography, R9) · ws09 Citation Clinic (works cited + in-text set, R10) · ws10 Portfolio and Revision Plan (portfolio plan + reflective memo, R2).

---

## 5. Figure plan (programmatic SVG, real font metrics)

fig-01 recursive process cycle · fig-02 rhetorical situation elements · fig-03 thesis anatomy (T = Claim + Scope + Reason) · fig-04 patterns of organization · fig-05 paragraph anatomy · fig-06 Toulmin-style argument model · fig-07 argument map tree · fig-08 sentence-boundary decision tree · fig-09 editing passes · fig-10 diction ladder · fig-11 source evaluation and lateral reading · fig-12 synthesis matrix · fig-13 documentation flow · fig-14 genre map (purpose x audience) · fig-15 consistency against validity.

Every figure carries <title> and <desc>; every element id is namespaced (fig-<slug>-*); check_svg.py fails on any text overflow.

---

## 6. Widget inventory (all zero-network, all answers authored at build time)

ch02-prompts (seeded inquiry generator) · ws01 (situation worksheet) · ws01-tag (click-to-tag passage annotator) · ws01-check (mc) · ws02 (thesis worksheet + diagnostic) · ws02-check (mc) · ch10-rigor (validity diagnosis drill) · ws03 (outline builder) · ws04 (paragraph workshop with live counters) · ws04-check (mc) · ws05 (boundary drill) · ws05-combine (sentence-combining drill) · ws06 (style pass drill) · ws06-dict (diction sort) · ws07 (peer-review checklist + priority formula) · ws08 (source evaluator + annotation fields) · ws08-eval (mc) · ws09 (citation clinic) · ws09-check (mc) · ws10 (portfolio plan + counters) · ap01-scorer (analytic rubric self-scorer) · ap02-selftest (grammar self-test) · ap04-annot (model passage annotation practice).

---

## 7. Locked build ORDER (canonical; also in source/order.json)

fm, ch01, ch02, ch03, ch04, ch05, ch06, ch07, ch08, ch09, ch10, ch11, ch12, ch13, ch14, ws01, ws02, ws03, ws04, ws05, ws06, ws07, ws08, ws09, ws10, ap01, ap02, ap03, ap04, ap05, res, gl.

Files on disk in source/content/ must match this list exactly (audit_order.py fails on any orphan).
