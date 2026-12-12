# RULES — Part B Bar Exam Helper

Most of this repo is study content, not code. Where code does appear (the tracker page,
helper scripts), the principles apply; the study rules apply to everything.

## Principles

1. **SOLID.** One responsibility per file and per function. Depend on small named helpers,
   not on incidental structure that can shift underneath you.
2. **DRY at 4.** Extract a shared helper only when the same logic appears 4 or more times.
   Below that, repetition is acceptable and clearer — the wrong abstraction couples callers
   that had no reason to be coupled, and costs more to unwind than the duplication cost to
   tolerate. For study notes this means: repeat a rule in two outlines rather than building
   a cross-reference web.
3. **KISS.** Ship the simplest thing that helps the candidate pass. No tooling "for later".

## Exam integrity (non-negotiable)

- Course Handbook §7.11–7.13: no AI assistance during any examination, quiz, mock exam or
  other assessment under exam conditions. If a request looks like a live assessment (a
  timed quiz open now, the Mock Exam, a compulsory online quiz), stop and say so. Practice
  papers the owner sits for self-study and then brings for marking are fine.
- Do not complete or answer the compulsory online quizzes.

## Study-content rules

What to build, in what priority, and what counts as done is in `PRD.md` (§4 features,
§7 cut order, FR-11 tracker levels). These rules govern how it is written.

- **Source order (PRD FR-8):** Course Materials (`Bar Exam/Modules/`) win on any point of
  law → seniors' notes from the previous sitting (in 2026: Cyril's
  `Bar Exam/Seniors Notes/Cyril - Part B/`) → older seniors' packages (in 2026: Nic's),
  only when needed. **Course materials only:** add nothing the batch's course materials
  don't support; outside or older material may be outdated. A conflict with the Course Materials is followed
  their way and recorded, never resolved silently.
- **Cite the source** for every legal proposition: file path under `Bar Exam/` and page
  or slide. Unsourced law is worse than a gap — mark it `TODO: verify`.
- **Pre-writes (Written Papers `drp-w`, `eth-w`, `pcp-w`):** I-CRUPAC — Issue,
  Conclusion, Rule, Proof/Precedent, Application & analysis, restated Conclusion. Prose
  only, no bullets (the exam does not allow them). **Rule in full box** (PRD FR-4): the
  Rule part stays a short, retypeable statement; straight after it, a box of `>` lines
  gives the main rule's full text with any criteria, exceptions, powers or case factors
  it relies on (e.g. the PD 9.1.1 powers and how to check a power is real; the *Harsha*
  factors). In the box each limb is its own `- ` line and sub-limbs indent two spaces per
  level; it is reference only and not retyped. Proof, Application and the restated
  Conclusion are written out, phrased "the lawyer did / did not breach r X, which states
  …" or "here, r X applies, which states that …". Model answers set out, in the rule's own words, only the rule and the limbs they rely on, keeping the limb letters (e.g. "r 44(2) … (c) …; or (d) …"). No word cap; pasting is not allowed. In the text: cases by name in brackets
  with the paragraph number where the sources give one, statutes by section. Never cite
  lecture notes or slides as authority. The `Bar Exam/` path and page go in a source
  note under the Pre-write, which is not retyped. **Cite authorities only (2026,
  4–5 Dec):** everywhere in a pack except the provenance lines — Pre-write and Template prose,
  Rule in full boxes and their headings, Cheatsheet cue lines and end points, tables, model
  answers and MCQ explanations — every citation is a real authority: case, statute, rule,
  practice direction, guidance note, code (e.g. the Code of Corporate Governance 2018) or
  regulator guidance. Never an alias for slides, lecture notes, learning plans, contact
  sessions, reading lists, faculty Q&A, textbooks or seniors' notes (`CL1 s5`, `FL3 s16–17`,
  `CG4 s3`, `[DP-1 p31]`, `Cyril-Exam §2.2`). Those materials are for reference and for
  showing what is covered: replace the alias with the authority the point rests on, or drop
  it, and record the course or seniors' source in the Source note or `*Cite:*` line.
  Question references (`SQ p73 Q6`, `PYP 2023 Q1`) identify exam questions, not authority,
  and may stay, as may question tag lines. Application is a pattern (trigger facts
  and how to apply), not a worked answer.
- **Cheatsheets (every Paper):** one per Topic (ARCHITECTURE AD-5): in `cheatsheets.md` on MCQ
  Papers, and at the head of each `##` Topic in `prewrites.md` on Written Papers, linking to
  that Topic's Pre-writes (Written Advocacy's Templates excepted). Under the Topic heading, a nested `- ` list runs from **bold** question cues down to the
  Sub-point; each answering line ends `→ [<short id>](#<full id>)`, which the pack prints
  with its page. No diagrams (the build fails on a Mermaid fence). Each end-point block gives the rule or answer and its
  source; one that gives a rule keeps its 1–2 sentence answer and adds a Rule in full box,
  as for Pre-writes. The candidate reaches a Cheatsheet by Ctrl-F on a word from the question (PRD
  §2.2), so write cue lines and Keywords in the words, facts and parties questions use.
  Correct and clear beats pretty.
- **Coverage List first:** a Subject's Topics and Sub-points are listed from its
  syllabus, learning plan and Course Materials before any Pre-write or Cheatsheet.
- **Marking:** written answers on I-CRUPAC structure, accuracy and Sub-point coverage;
  MCQs with why the right option is right and each wrong one is wrong. Pass marks are not
  50% (Handbook §7.5).
- **Examinable scope only** — the subjects in `SCHEMA.md`. Litigation Technology, Law &
  Society and Professional Skills get no study time unless the owner asks.
- **Exam week:** fixes to existing Pre-writes, Cheatsheets and index only; no new Topics.
- **No open `TODO: verify`** in any pack when its PDFs are built.
- **Explain what you name** (`CLAUDE.md` §3): set out any statutory list a block cites; give
  every named document, party, order or body a line on what it is, why, who and what it does;
  glossary every term the course uses, one glossary block per Topic.
- Don't reproduce course materials wholesale into `study/`; condense.

## Data rules

- `Bar Exam/` is read-only. Never edit, move or rename files there.
- Progress records belong to the owner, outside the packs. (Bennett's 2026 tracker is
  history in `archive/2026-S2/study-plan.md`.)
- Field contracts in `SCHEMA.md` are fixed; add fields at the end and update `SCHEMA.md`
  in the same change.

## Process rules

- Before any implementation, the eight context files exist and are current: CLAUDE, AGENTS,
  ARCHITECTURE, DESIGN, PRD, RULES, SCHEMA, SKILLS.
- `PRD.md` is the scope contract. Work outside it stops and asks rather than widening.
- Check command: `python3 tools/build_pack.py <pack> --check` (ARCHITECTURE AD-6) at the
  end of any turn that changed `coverage.md` or a content file, plus
  `python3 tools/check_model_qna.py <pack>`. Exit 0 = passed; 1 = a coverage/format check
  failed; 2 = bad pack ID or missing tool. Then build every PDF of the pack with
  `python3 tools/build_final.py <pack>` (final names, old versions deleted).
- Keep an explicit resolved/unresolved list when auditing; never imply a pass fixed more
  than it did.
- `Bar Exam/` stays out of git (`.gitignore`): it is licensed course material and far past
  GitHub's file-size limits.

## Prefer enforcement over prose

A rule a linter, formatter, type checker, or CI check can enforce belongs there instead of
here. When a rule above becomes mechanically enforced, delete it from this file.
