@AGENTS.md

# Part B Bar Exam Helper — project guide

Keep this file current and short: after every change, remove anything stale and fold new
facts into the sections below. It is the handover; nothing else is.

**Read these first:** `README.md` (what's here, the 2026 lessons, how to update the packs) ·
`PRD.md` (scope, features, cut order) · `ARCHITECTURE.md` (`study/` file formats, builder, write
ownership) · `SCHEMA.md` (paper IDs, `study/` layout) · `RULES.md` (exam integrity, source order,
I-CRUPAC, Cheatsheet and citation rules) · `AGENTS.md` (main session v paper sessions) ·
`SKILLS.md` (which skill wins which job). Anything below that contradicts them is stale and
should be fixed here, not there.

## 1. What this is

Searchable Reference Packs for the Singapore Part B Bar Examinations, one per paper, built
from the course library in `Bar Exam/` (git-ignored, licensed). Bennett built them for the
2026 Session 2 sitting (eight two-hour papers, 1–11 Dec 2026, open book with a second
reference device) and released the **final edition on 12 Dec 2026** for later batches.
Each `study/<pack>/` holds the Markdown sources and the PDFs built from them: the Reference
Pack and its Topic packs, the Model Q&A, the Practice Pack and the Key Concepts file.

The workflow the packs serve (PRD §2.2): read the syllabus and learning plan, then study
from the pack and the Model Q&A. In the exam, find the Topic, Ctrl-F a keyword, and follow
the Cheatsheet to the end point (MCQ) or Pre-write (written). The Model Q&A shows the kinds
of question each Topic produces.

Bennett's 2026 tracker, study schedule, audits and weak-spot lists are history in
`archive/2026-S2/`; nothing reads them.

## 2. How to work on it

- **Start of a session:** ask the owner (whoever is using the repo now) which batch and
  which paper they are working on. Their course library must be in `Bar Exam/` before any
  content work; without it, only the PDFs and Markdown are usable.
- **Every Markdown change** ends with `python3 tools/build_pack.py <pack> --check` passing
  with 0 `TODO: verify`, then `python3 tools/build_final.py <pack>`, which rebuilds every PDF
  of that pack under its `-final` name and deletes the PDFs it replaces. Never hand-edit or
  hand-rename a PDF. A new batch changes `EDITION` at the top of `tools/build_pack.py` once.
- **What `build_final.py` runs:** the full pack (`build_pack.py <pack>`); one Topic pack per
  Subject (`--topic N`, Subject N only, checks still run on the whole Paper); the Model Q&A
  (`--questions`; the drp-w packs read `cl-`/`wa-model-questions.md` through a temporary
  copy); the Practice Pack (`build_practice.py <paper>`, written to `study/drp-w-cl/` for
  drp-w, CL + WA merged); the Key Concepts PDF (`build_concepts.py <pack>`, if
  `<pack>-key-concepts.md` exists); and, for drp-m, `arbitration-explained.html`. To add a
  Topic pack slug or a new pack, edit the `PACKS` table in `build_final.py`.
- **eth-w Model Q&A:** `model-questions.md` is generated. Run
  `python3 tools/assemble_eth_questions.py` after changing `model-answers.md`, `drills.md`
  or `pyp-facts.md`; never edit it by hand.
- **Model Q&A coverage:** `python3 tools/check_model_qna.py <pack>` must exit 0: every
  coverage Sub-point has a tagged question.
- **Practice Pack:** it only rearranges the Model Q&A Markdown; fix content there. A question
  counts as past-paper if its tag-line source starts `PYP <year>`, `<year> ` or names the
  Sample Questions.
- **Non-core = blue:** label only non-core material; unlabelled means core. Markers the
  builders print blue: `(non-core)` at the end of a `###`/`##` heading or coverage Sub-point;
  a paragraph, bullet, box or first table cell starting with `(non-core`; `· non-core` as the
  last field of a question tag line. Classify from the Learning Plan's markings only: core
  unless the batch's materials explicitly mark it optional or non-core.
- **Key Concepts files** (`<pack>-key-concepts.md`): the harder concepts in plain language,
  each pointing to its pack blocks; no new law. Their version line names
  `<prefix>-reference-pack-final.pdf`; check their block numbers after renumbering a pack.
- **Authorities folders:** `study/<id>/authorities/` holds the statute, rule and case copies a
  pack cites, for `clk-m`, `drp-m`, `drp-w-cl`, `drp-w-wa`, `pcp-w` (both PCP papers) and
  `ccp-1` (both CCP papers); `eth-w` has none. Files are git-ignored by the folder's own
  `.gitignore`; only `INDEX.md` (file, version, outdated flags, what's missing) is tracked.
  SSO blocks curl and WebFetch (403): find codes with the in-app browser, then download
  through the owner's own browser on `…/Act/<CODE>?ViewType=Pdf`. Downloads need the owner's OK.
- **Finding sources** (in `RULES.md` source order): `Bar Exam/Modules/<module>/<n. subject>/`
  for course materials, including every Contact Session deck; seniors' notes under
  `Bar Exam/Seniors Notes/` (in 2026: Cyril's `For exam/finalised muggers/<module>` and
  `For exam/Exam files/`, then Nic's `3. PYP/`, whose `PYP index.md` lists gaps and format
  changes, and `4. Nic Exam Go Pack/`); `Bar Exam/Sample Questions/` for the batch's samples.
  Use `pdftotext -layout` to search PDFs.

## 3. Gotchas that cost real time

All observed in the 2026 sitting.

- **Named-but-not-explained blocks fail in the exam (ccp-1 paper, 9 Dec).** Three things were
  asked that the pack only gestured at: the liquidator's powers (2-17 said "s 144" without
  listing them, in a non-core section), the key bond documents (0-35 named seven with a few
  words each; the paper asked why each is made, who it's for, what it does) and "obligor" (in
  no slide, only one reading). Earlier, pcp-w Pre-writes said "a bailable offence" without
  saying which offences are bailable (1 Dec). When writing or checking a block: set out any
  statutory list it cites; give every named document, party, order or body a line on what it
  is, why, who and what it does; don't leave non-core sections thin; glossary every term the
  course uses, including terms found only in readings.
- **Covered is not answered (drp-m paper, 2 Dec).** "Who should a party unsure about
  mediation ask?" sat in a covered Topic, but no block answered it directly. Check every
  past-paper and Sample Question against the block it relies on: the block must state the
  answer or the rule that yields it.
- **Branching Pre-writes can't be used under time pressure (pcp-w, 7 Dec).** pcp-w-0-38
  mixed a guilty plea and a claimed trial in one Application. One scenario per Pre-write,
  each with its own Issue, Conclusion and Application.
- **Course aliases leak into answers (4–5 Dec).** "(FL3 s16–17)" appeared in a model answer and
  "(CG4 s3)" in a box heading. Only authorities outside Source notes and `*Cite:*` lines.
- **Contact Session decks get missed (8 Dec).** The ccp-1 and ccp-2 packs lacked several Contact
  Session decks until a file-by-file check, and one (Banking CS2) changed the Mainboard
  profit test from S$30m to S$10m. List every file in each module folder against the
  pack's coverage source table.
- **A template can state a rule wrongly (eth-w, 2 Dec).** The r 9(5) PCR template applied to a
  knowing misstatement; a likely-issue probe the day before the paper found it. Before an
  exam, probe each pack with likely questions written from the syllabus and slides.

Only observed mistakes belong here — something that actually went wrong, not something that
looks like it might.

## 4. Working with the owner

- Suggest a skill or subagent in one line before non-trivial work; propose, don't
  auto-delegate.
- Mark unknowns as `TODO: verify` rather than guessing, especially points of law. None may
  remain when PDFs are built.
- Add nothing that isn't in the batch's course materials: outside material may be outdated.
