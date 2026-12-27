# Curriculum Specification — English Composition I Interactive Workbook

Project: **Writing the Situation: An Interactive English Composition I Textbook**
Delivery target: single self-contained HTML5 file (+ byte-identical index.html), Apache-2.0, zero runtime network cost.
Provenance: all prose, figures, drills, and datasets in this project are original to this build. No prose, figures, or exercises were copied from the exemplar texts inspected below; those texts were used only for structural and pedagogical calibration.

---

## 1. Sources inspected for calibration (Phase 0)

### 1.1 Institutional syllabi (real, retrieved, and read)

| ID | Institution / course | Document | What it contributed |
| --- | --- | --- | --- |
| SY-1 | Cuyahoga Community College — ENG 1010 College Composition I | c uyahogaccoutlines.z20.web.core.windows.net/English/ENG-1010.pdf (retrieved, 10 pp.) | Outcome set: rhetorical strategies (summary, analysis, report, reflection, narration, proposal, persuasion, argumentation) with response and revision; critical reading outcomes (main point vs. supporting detail, themes/images/motifs, objectivity and reliability, purpose and audience); editing outcomes (grammar, syntax, organization, logic, development, coherence, significance; "college level writing is a process that requires constant revision and editing"); source outcomes (primary vs. secondary, credibility/relevance/bias, integration, documentation, plagiarism). Also the 5,000-word / ~20-page portfolio floor and the "70% of the final grade based on the composing process." |
| SY-2 | Windward Community College (University of Hawai'i system) — ENG 100 Composition | windward.hawaii.edu/wp-content/uploads/sites/3/syllabus/2025/Spring/Spring2025-ENG100-60119.pdf (retrieved, 16 pp.) | Audience framing: "introduction to writing for a scholarly audience" whose readers "will double-check what you say." Content topics: writing process, writing arguments, writing from experience, effective research, source documentation, patterns of organization, audience and purpose. Assessment cadence: three papers with peer-review and conference stages, annotated bibliography, research exercises, portfolio. |
| SY-3 | Northeast Texas Community College — ENGL 1301 English Composition I (8-week hybrid) | ntcc.edu/sites/default/files/hb2504/documents/14562.pdf (retrieved) | Five published Student Learning Outcomes: (1) individual and collaborative writing processes; (2) develop ideas with appropriate support and attribution; (3) write in a style appropriate to audience and purpose; (4) read, reflect, respond critically to varied texts; (5) use edited American English in academic essays. Also the course-structure split: drafts, peer review, and a 5–7 page research essay in MLA. |
| SY-4 | University System of Georgia eCore — ENGL 1101 English Composition I (system-wide shared syllabus) | Public syllabus text for the system course (retrieved via the USG eCore syllabus index; the hosted PDF endpoint returned HTTP 500 on repeated attempts, so the published syllabus text and unit breakdown were used) | Unit-level pacing consensus: writing well → writing academically → connecting with your audience; personal narrative → informative writing → outline-based organization → MLA source integration → revising; argumentative essay → research and annotated bibliography → building an argument. Unit-length structure and the "College Writing as a Conversation" frame. |
| SY-5 | Merced College — Zero Textbook Cost / OER English guide | libguides.mccd.edu/ZTC_OER/English | ZTC/OER program context: how a course replaces a commercial text with open materials and what that implies for the "required instructional materials" conversation. |

### 1.2 Open-access exemplar textbooks (calibration only)

| ID | Exemplar | URL | What it calibrated |
| --- | --- | --- | --- |
| EX-1 | *Writing Guide with Handbook* (OpenStax) | openstax.org/details/books/writing-guide-with-handbook | Chapter depth and genre-first organization (20 chapters in 3 larger units), handbook treatment of grammar/MLA as reference rather than core sequence, review consensus that the text covers narrative, problem-solution, rhetorical analysis, annotated bibliography, and argument. |
| EX-2 | *Writing for Success* (Jennifer Parrott, USG OER) | open.umn.edu/opentextbooks/textbooks/53 | Sequencing from introduction → sentence skills → refining technique → writing process → essay → rhetorical modes → research and citation; chapter-length target of 10–20 minutes of reading with activities; "purpose statements / tips / key takeaways / end-of-chapter quizzes" as a workable section rhythm. |
| EX-3 | *Writing in College* (Amy Guptill et al., Open SUNY) | knightscholar.geneseo.edu/cgi/viewcontent.cgi?article=1008&context=oer-ost | Chapter titles as teachable moves ("What Does the Professor Want?", "Constructing the Thesis and Argument — From the Ground Up", "Back to Basics: The Perfect Paragraph", "Clarity and Concision"); assumption that students arrive with high-school formal conventions and must move beyond the five-paragraph form; each chapter independent and paired with exercises. |
| EX-4 | FASTrack WRIT 102 Writing Guide (Lumen Learning) | courses.lumenlearning.com/olemiss-readinganthology/chapter/making-and-supporting-claims/ | The central-claim / minor-claim / subclaim vocabulary and the treatment of a claim's "settleability" by evidence. |
| EX-5 | *Composing Ourselves and our World* (Burrows, Fowler, Fowler, Locklear; LibreTexts) | human.libretexts.org/Bookshelves/Composition/Introductory_Composition/Book:_Composing_Ourselves_and_our_World_(Burrows_Fowler_and_Locklear) | The "Think Rhetorically" / "Navigating Genres" framing of recurring situations and genre as a social response. |

### 1.3 Calibration decisions taken from these sources

- **Sequence**: process first, then language, then evidence, then genres — matching SY-1 and SY-4 pacing consensus, not the genre-first order of EX-1.
- **Weighting**: the composing process dominates the grade (SY-1's 70% figure is adopted as the book's recommendation).
- **Voice**: direct, second-person, task-oriented workbook voice (EX-2), not encyclopedia voice.
- **Depth**: chapter length scaled up over EX-2 because each chapter here carries a live interactive lab.
- **Every chapter ends in a working artifact** (a paragraph, a thesis, a claim map, a source set), not only in comprehension questions.

---

## 2. Student Learning Outcome (SLO) matrix

SLOs are synthesized from SY-1, SY-3, SY-4 and the pacing implied by SY-2. Every SLO is mapped to taught chapters, a shipped interactive assessment, and a graded artifact.

| SLO | Statement | Source | Taught in | Assessed by | Graded artifact |
| --- | --- | --- | --- | --- | --- |
| SLO-1 | Analyze a rhetorical situation — purpose, audience, context, genre, voice — and explain how it shapes choices in a specific text. | SY-1, SY-3, SY-4 | ch01, ws01 | Drill ws01-q1..q6; annotator ws01-tag | Rhetorical situation memo (ws01) |
| SLO-2 | Apply a recursive writing process (invention, planning, drafting, revising, editing) using prewriting, outlines, and peer review. | SY-1, SY-3, SY-4 | ch02, ch03, ch04, ch05, ws02, ws03, ws07 | Process log check (ws03); peer-review checklist (ws07) | Process portfolio (ap05) |
| SLO-3 | Develop a focused, arguable thesis and a set of subclaims that could actually be proved. | SY-1, SY-3 | ch03, ch04, ws02 | Thesis diagnostic (ws02); mc ws02-check | Revised thesis + rationale (ws02) |
| SLO-4 | Organize writing with a governing pattern of organization and a coherent outline. | SY-1, SY-4 | ch03, ws03 | Outline builder (ws03) | Argument map / outline (ws03) |
| SLO-5 | Develop paragraphs with a controlling point, layered support, explanation, and a link to the next idea. | SY-1, EX-3 | ch04, ws04 | Paragraph workshop (ws04); mc ws04-check | One fully developed paragraph (ws04) |
| SLO-6 | Control sentence boundaries and sentence structure: fragments, run-ons, comma splices, parallelism. | SY-1, SY-3 | ch06, ws05 | Boundary drills (ws05); sentence-combining drill | Revised sentence set (ws05) |
| SLO-7 | Use precise diction, an appropriate tone/register, and varied sentence structure for a given audience and purpose. | SY-3, SY-1 | ch07, ws06 | Style-pass drill (ws06); diction sort (ws06) | Before/after style pass (ws06) |
| SLO-8 | Read critically across print, visual, and digital texts: main point, supporting detail, pattern, credibility, and bias. | SY-1, SY-4 | ch01, ch09, ch11, ws08 | Source evaluation drill (ws08) | Annotated bibliography (ws08) |
| SLO-9 | Locate, evaluate, and integrate sources: primary vs. secondary vs. tertiary; credibility, relevance, currency, and bias. | SY-1, SY-4 | ch11, ws08 | Evaluator (ws08-eval) | Source set + synthesis matrix (ws08) |
| SLO-10 | Integrate sources ethically (summary, analysis, synthesis) and document them in MLA style without plagiarizing; disclose AI assistance honestly. | SY-1, SY-4, SY-2 | ch11, ch12, ws09 | Citation clinic (ws09); mc ws09-check | Works-cited page + in-text citations (ws09) |
| SLO-11 | Produce substantial essays in expository, analytical, reflective/narrative, and argumentative modes for real situations. | SY-1, SY-3, SY-4 | ch09, ch10, ch13, ch14 | Drafting labs | Reflective essay, analysis essay, research-based argument essay |
| SLO-12 | Edit recursively with editing passes, conference, and peer review; produce a clean, correctly formatted final copy. | SY-1 | ch05, ch07, ch08, ws07, ap03 | Editing-passes checklist (ap03) | Final portfolio (ap05) |
| SLO-13 | Distinguish an internally consistent argument from a valid one; name a failure of reasoning precisely (invalid, unsound, overgeneralized, question-begging, equivocating) and repair it. | SY-1, SY-3 | ch10 | ch10-rigor (validity diagnosis drill) | Research-based argument scored on validity (R10) |

---

## 3. Course pacing map

Term: 16-week semester, three-credit course, two writing conferences and one peer-review cycle per major paper (SY-2 practice adopted as the default). The book is built to be used in order through Unit 1, with Units 2–4 referenced from the writing they support.

| Week | Unit | Chapter | Live artifact due |
| --- | --- | --- | --- |
| 1 | 1. Writing as a Process | ch01 The Writing Situation | — |
| 2 | 1 | ch02 Discovery | Exploratory journal (ws01 memo) |
| 3 | 1 | ch03 Planning and Organizing | Thesis + outline (ws02, ws03) |
| 4 | 1 | ch04 Drafting and Paragraphs | Draft 1 + first paragraph (ws04) |
| 5 | 1 | ch05 Revision and Editing | Peer-reviewed draft (ws07) |
| 6 | 2. Language and Style | ch06 Sentence Boundaries and Structure | ws05 submission |
| 7 | 2 | ch07 Words, Tone, and Clarity | ws06 submission |
| 8 | 2 | ch08 Grammar That Travels | Grammar check (ap02 self-test) |
| 9 | 3. Ideas and Evidence | ch09 Exposition and Analysis | Reflective/analysis essay due |
| 10 | 3 | ch10 Argument and Persuasion | Claim map (ws03 revised) |
| 11 | 3 | ch11 Research and Sources | Annotated bibliography (ws08) |
| 12 | 3 | ch12 Documentation and Integrity | Works-cited page (ws09) |
| 13 | 4. Genres and Situations | ch13 Narrative and Reflection | Narrative essay draft |
| 14 | 4 | ch14 Public, Workplace, and Digital Genres | Memo + email set (ws10) |
| 15 | All | Revision conference + portfolio assembly | Final portfolio (ap05) |
| 16 | All | Presentation of portfolio + reflection | Portfolio + reflective memo |

Workload expectation: ~5,000 words of revised writing across the term (SY-1 floor), with 70% of the grade attached to the composing process (SY-1 practice), not to the final product.

---

## 4. Prerequisite floor and voice

**Assumed on arrival (not re-taught):** personal narrative writing; basic paragraph form; familiarity with essay parts; basic word-processing; reading of short published prose at a general-education level.

**Taught from scratch:** rhetorical situation and genre as decision tools; recursive process with named stages; thesis as a promise of arguable reasoning (not a topic); patterns of organization; paragraph unity/coherence; sentence-boundary control; diction and register; MLA documentation; source evaluation; synthesis; plagiarism and AI disclosure; peer review as a genre with its own conventions.

**Voice:** direct second person, teacher-to-student workshop tone. Instructions are imperatives that name a deliverable. Examples are named, fictional, and labeled as constructed cases. Feedback on student work is described as what a teacher would say, not as praise.

**Language policy:** American edited English is the target standard (SY-3 outcome 5). The book never marks non-standard varieties of English as errors; it treats dialectal features as choices, and focuses correction on structure, boundaries, and clarity. Multilingual writers are addressed directly in ch08 and ch12 with strategies that preserve voice.

---

## 5. Assessment and rubric inventory

| Assignment | Type | Length | Rubric | Chapter/WS |
| --- | --- | --- | --- | --- |
| Rhetorical situation memo | Analysis | 300–400 words | R1 Situation Analysis | ws01 |
| Exploratory journal | Informal | 600 words | R2 Process Evidence | ch02, ws02 |
| Thesis + rationale | Analysis | 150 words + 120 words | R3 Thesis Control | ws02 |
| Argument map / outline | Plan | 1–2 pages | R4 Organization | ws03 |
| Developed paragraph | Focused paragraph | 150–250 words | R5 Paragraph Development | ws04 |
| Peer review memo | Collaboration | 300 words | R6 Peer Review | ws07 |
| Reflective or narrative essay | Genre | 750–1,000 words | R7 Purpose and Voice | ch13 |
| Analysis essay | Genre | 1,000–1,200 words | R7 + R8 Analysis | ch09 |
| Annotated bibliography | Research | 8–10 entries | R9 Source Evaluation | ws08 |
| Research-based argument essay | Genre | 1,500–2,000 words | R10 Argument and Evidence | ch10, ch12 |
| Process portfolio | Portfolio | 5,000 words total | R2 + all | ap05 |

Rubrics R1–R10 are analytic: each criterion states observable evidence, carries an explicit level scale, and carries an explicit weight. R10 also publishes its scoring formula with a worked example (see ch12 and ap01). All rubric formulas are machine-verified by source/verify_formulas.py.

---

## 6. Canonical terminology and notation glossary

Terms are used consistently across all chapters; the glossary in ap02 defines each with the book's working definition.

rhetorical situation; genre; genre convention; context; voice; stance; register; tone; diction; purpose; audience; primary audience; secondary audience; invention; prewriting; freewriting; clustering; questioning; inquiry; argument; argument form; inference; consistency; validity; soundness; overgeneralization; question-begging; equivocation; claim; central claim; thesis; subclaim; evidence; warrant; qualifier; rebuttal; counterargument; synthesis; summary; paraphrase; quotation; analysis; commentary; pattern of organization; cause and effect; compare and contrast; problem and solution; spatial; chronological; unity; coherence; cohesion; topic sentence; controlling idea; elaboration; explanation; transition; topic transition; logical connective; paragraph; body paragraph; introduction; conclusion; thesis statement; outline; working outline; scratch outline; argument map; recursive process; drafting; revision; editing; proofreading; editing pass; peer review; writer's talk; freewriting; sentence boundary; complete sentence; fragment; run-on; fused sentence; comma splice; semicolon; colon; dependent clause; independent clause; parallel structure; coordination; subordination; diction; concrete diction; abstract diction; formal diction; informal diction; wordiness; nominalization; passive voice; active voice; sentence variety; choppy sentences; fused/overlong sentences; agreement; pronoun reference; dangling modifier; misplaced modifier; parallel structure; comma; semicolon; colon; hyphen; apostrophe; quotation marks; plagiarism; accidental plagiarism; patchwriting; close paraphrase; common knowledge; fair use; in-text citation; works-cited page; MLA style; primary source; secondary source; tertiary source; credibility; relevance; currency; bias; lateral reading; synthesis matrix; annotated bibliography; summary vs. analysis vs. synthesis; AI-assisted drafting; disclosure statement.

Notation used in this book:
- Thesis formula: **T = Claim + Scope + Reason** (claim, what it covers, why it matters).
- Argument formula: **C → W → E** (claim, warrant, evidence), with **Q** (qualifier) optional.
- Rubric formula: **score = (sum of level x weight) / (sum of weight x max level) x 100**.
- Peer review formula: **priority = (severity x frequency)**, severity on 1–3, frequency on 1–3.

---

## 7. Curated open-access web resources (W1–W30)

Every URL below is free to read, requires no account, and is not paywalled. Each entry states what it is good for and where it stops. All entries are re-checked live by source/verify_links.py at build time; any URL that fails is pruned before shipping.

| ID | Resource | URL | Good for | Where it stops |
| --- | --- | --- | --- | --- |
| W01 | *Writing Guide with Handbook* (OpenStax) | https://openstax.org/details/books/writing-guide-with-handbook | Genre-based model essays and full assignments you can compare against | It models genres; it does not diagnose your own draft |
| W02 | Open Textbook Library record for *Writing Guide with Handbook* | https://open.umn.edu/opentextbooks/textbooks/1125 | Peer reviews and formatting options (PDF, online, print) | Reviews are opinions, not course outcomes |
| W03 | *Writing for Success* (USG OER) | https://open.umn.edu/opentextbooks/textbooks/53 | Short, self-contained chapters with takeaways and quizzes | Less depth on research and documentation than this book |
| W04 | *Writing in College* (Open SUNY) | https://open.umn.edu/opentextbooks/textbooks/247 | The "what does the professor want?" frame and the perfect-paragraph chapter | Written for students who already know five-paragraph form |
| W05 | FASTrack WRIT 102 Writing Guide (Lumen) | https://courses.lumenlearning.com/olemiss-readinganthology/chapter/making-and-supporting-claims/ | Central claim, subclaim, and evidence vocabulary | Local course context; not a full course sequence |
| W06 | Purdue OWL — The Rhetorical Situation | https://owl.purdue.edu/owl/general_writing/academic_writing/rhetorical_situation/index.html | The five elements of a rhetorical situation with examples | Encyclopedia-style; no exercises |
| W07 | Purdue OWL — Establishing Arguments | https://owl.purdue.edu/owl/general_writing/academic_writing/establishing_arguments/index.html | Argument structure, evidence types, organizing an argument | Assumes you already have a position |
| W08 | Purdue OWL — Paragraphs and Paragraphing | https://owl.purdue.edu/owl/general_writing/academic_writing/paragraphs_and_paragraphing/index.html | Paragraph unity and length consistency | Narrow scope; no revision workflow |
| W09 | Purdue OWL — Conciseness | https://owl.purdue.edu/owl/general_writing/academic_writing/conciseness/index.html | Concrete edits that remove wordiness | Can over-trim when applied mechanically |
| W10 | Purdue OWL — Sentence Variety | https://owl.purdue.edu/owl/general_writing/academic_writing/sentence_variety/index.html | Diagnosing choppy, repetitive, and long sentences | Tips, not a diagnostic sequence |
| W11 | Purdue OWL — Using Appropriate Language | https://owl.purdue.edu/owl/general_writing/academic_writing/using_appropriate_language/index.html | Formality levels, euphemism, bias-free language | English-language-centric; limited ESL scaffolding |
| W12 | Purdue OWL — Active and Passive Voice | https://owl.purdue.edu/owl/general_writing/academic_writing/active_and_passive_voice/index.html | When passive voice is a tool, not an error | Not connected to thesis strength |
| W13 | Purdue OWL — Logic in Argumentative Writing | https://owl.purdue.edu/owl/general_writing/academic_writing/logic_in_argumentative_writing/index.html | Fallacies, warrants, and enthymemes | Catalog of errors; no drafting help |
| W14 | Purdue OWL — Conducting Research | https://owl.purdue.edu/owl/research_and_citation/conducting_research/index.html | Search strategies and research stages | Database-specific advice varies by campus |
| W15 | Purdue OWL — MLA Style | https://owl.purdue.edu/owl/research_and_citation/mla_style/index.html | Container-based citation and in-text citation forms | Follow your instructor's required edition (MLA 9) |
| W16 | Purdue OWL — Avoiding Plagiarism | https://owl.purdue.edu/owl/avoiding_plagiarism/index.html | Plagiarism types and prevention habits | No treatment of AI-assisted drafting |
| W17 | MLA Style Center | https://style.mla.org/ | Authoritative MLA 9 guidance and sample citations | Reference only; no composition instruction |
| W18 | GMU Writing Center — Writing as a Process | https://writingcenter.gmu.edu/writing-resources/writing-as-process/ | Low-stakes, low-stakes-heavy model of recursive writing | Center-specific procedures |
| W19 | Merced College ZTC/OER English guide | https://libguides.mccd.edu/ZTC_OER/English | How OER adoption works and what it costs students | Program context, not course content |
| W20 | OER Commons | https://oercommons.org/ | Searching for course-level open materials | Search results need vetting by you |
| W21 | USG OER English textbooks | https://oer.galileo.usg.edu/english-textbooks/23 | The Georgia system-wide composition sequence and its OER texts | State-system scope |
| W22 | *Composing Ourselves and our World* (LibreTexts) | https://human.libretexts.org/Bookshelves/Composition/Introductory_Composition/Book:_Composing_Ourselves_and_our_World_(Burrows_Fowler_and_Locklear) | "Think rhetorically" and "navigating genres" framing | Peer-reviewed but not an accredited text |
| W23 | Cambridge Dictionary Grammar | https://www.dictionary.cambridge.org/grammar/ | Quick grammar and usage reference | Reference entries; no exercises |
| W24 | *The Elements of Style* (Strunk & White, public domain edition) | https://www.gutenberg.org/ebooks/37134 | Short, opinionated rules for plain style | 1918-era norms; use as argument, not law |
| W25 | *Frankenstein* (Mary Shelley) | https://www.gutenberg.org/ebooks/84 | A full primary text for close reading and citation practice | No instructor annotations |
| W26 | *The Metamorphosis* (Franz Kafka) | https://www.gutenberg.org/ebooks/5200 | A short text for narrative, tone, and unreliable-narrator analysis | Translated; translation choice affects wording |
| W27 | MIT Shakespeare | https://shakespeare.mit.edu/ | Full-text Shakespeare with search and scene navigation | No modern criticism attached |
| W28 | Academy of American Poets | https://poets.org/ | Contemporary poetry for analysis and craft work | Small selection; not a curriculum |
| W29 | Directory of Open Access Books | https://www.doabooks.org/ | Peer-reviewed open books for deeper reading | Scholarly monographs, not first-year-level texts |
| W30 | Open Textbook Library | https://open.umn.edu/opentextbooks/textbooks | The catalog for finding an OER replacement for any course text | Catalog, not content |

---

## 8. Scope decisions and exclusions (agent judgment, documented)

1. **No PDF is produced.** The deliverable is HTML5; the skill requires PDF only if explicitly requested.
2. **MLA is the documentation system taught**, because all three inspected Composition I syllabi name MLA. APA/Chicago are referenced in one table (ch12) but not taught.
3. **No automated essay grading.** All feedback is self-authored static content, rubric self-scoring, or deterministic heuristics that do not evaluate prose quality. This is a hard allowlist rule, not a limitation discovered later.
4. **The case-study cast is invented** (see BRIEFS.md) and every example source used in citation exercises is labeled fictional at the point of use.
5. **Unit count is four, not the exemplar's two or three**, because the book carries live labs that need their own units; the pacing map reconciles this to a standard 16-week term.
