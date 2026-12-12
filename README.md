# Part B Bar Exam Helper

Searchable study packs for the Singapore Part B Bar Examinations. Bennett built them for the
2026 Session 2 sitting (eight papers, 1–11 Dec 2026) and is passing them on to later batches.

This is the **final edition (12 Dec 2026)**. After the exams, every pack was checked against the
past papers, the 2026 Sample Questions and the lessons from the 2026 papers (below), then rebuilt.
Every PDF says "Final edition" on its cover and "final" in its running header.

## What's here

| Paper (2026 exam) | Format | Folder | Topic packs |
|---|---|---|---|
| DRP written: Civil Litigation (Tue 1 Dec) | Written | `study/drp-w-cl/` | — |
| DRP written: Written Advocacy (Tue 1 Dec) | Written | `study/drp-w-wa/` | — |
| DRP MCQ: Arbitration, Mediation (Wed 2 Dec) | MCQ | `study/drp-m/` | 2 |
| ETH written: Ethics & Professional Responsibility (Thu 3 Dec) | Written | `study/eth-w/` | — |
| PCP written: Criminal Litigation, Family Law (Mon 7 Dec) | Written | `study/pcp-w/` | 2 |
| PCP MCQ: Probate, Conveyancing, Muslim Law, Employment, PIPD (Tue 8 Dec) | MCQ | `study/pcp-m/` | 5 |
| CCP MCQ 1: Banking & Fundraising, Corporate Governance, Insolvency, Admiralty (Wed 9 Dec) | MCQ | `study/ccp-1/` | 4 |
| CCP MCQ 2: IP, M&A, Competition, Tax (Thu 10 Dec) | MCQ | `study/ccp-2/` | 4 |
| CLK MCQ: Data Protection & Cyber, Law & Tech, Comparative Laws, Conflict of Laws (Fri 11 Dec) | MCQ | `study/clk-m/` | 4 |

Each folder holds these PDFs:

| PDF | What it is |
|---|---|
| `<prefix>-reference-pack-final.pdf` | The exam-day file. Contents, then a **Cheatsheet** per Topic, then the end points (MCQ papers) or I-CRUPAC **Pre-writes** (written papers), then a keyword index. |
| `<prefix>-<n>-<topic>-reference-pack-final.pdf` | The same pack, one Subject only, so it is quicker to search. |
| `<prefix>-model-questions-final.pdf` | Past-paper, Sample and drill questions by Topic, each with its answer and the pack block it relies on. |
| `<paper>-practice-final.pdf` | The same questions laid out to sit like a paper, with the answer key at the back. The DRP written practice pack (Civil Litigation and Written Advocacy together) is in `study/drp-w-cl/`. |
| `<pack>-key-concepts-final.pdf` | The harder concepts in plain language, with worked examples and traps. Block numbers point into the reference pack. |

`study/drp-m/` also has `arbitration-explained-final.pdf`, a plain-language walk through the whole
Arbitration syllabus.

## Using a pack in the exam

- **Search first.** Ctrl-F a word from the question: a party, a document, a section number, a case
  name. Every Cheatsheet line, block title and Keywords line is searchable text.
- **Cheatsheets** run from bold question cues ("Can the liquidator…?") down to a link such as
  `2-17 (p 84)`, which jumps to the block with the answer.
- **Pre-writes** (written papers) are I-CRUPAC paragraphs to adapt and retype. Swap the
  `[square-bracket]` placeholders for the facts. The *Rule in full* box and the grey *Source note* are
  for checking only; don't retype them.
- **Glossary.** The first block of each Topic explains its terms in plain English.
- **Blue means non-core** (as the 2026 Learning Plans mark it). Unlabelled material is core. Non-core
  material was still examined in 2026, so don't skip it.

## Before you rely on it

- **It is built from the 2026 Session 2 course materials only**, and from statutes and rules as they
  stood in Nov–Dec 2026. Your Learning Plans, syllabus, Contact Session slides and SILE
  announcements may differ, and the law will have moved. Check anything a mark depends on.
- **Model answers are Bennett's, not official.** Where a past paper has no official answer, the tag
  line says so.
- **Exam integrity.** The Course Handbook bans AI assistance during any examination, quiz or mock
  sat under exam conditions. Use AI tools to build and revise packs, never during an assessment.
- **Not included:** the course library (`Bar Exam/`, licensed for personal study), the statute and
  case copies in each `authorities/` folder, and Bennett's own Ethics materials. Each
  `authorities/INDEX.md` lists what its pack cites and which version was used.

## Lessons from the 2026 papers

These are mistakes that cost marks or time in 2026, and what the packs now do about each one.

1. **A block that cites a list without setting it out is useless in an MCQ.** CCP Paper 1 asked
   about a liquidator's powers. The block said only "powers in s 144". Every cited list is now set out.
2. **Named documents need explaining.** The same paper asked why each bond document is made, who
   it is for and what it does, but the pack only named them. Every named document, party, order and
   body now has a line on what it is, why, who and what it does.
3. **Examiners use terms from the readings.** "Obligor" was in no slide, only one reading. Each Topic
   now opens with a glossary.
4. **Covering a topic is not the same as answering the question.** The DRP MCQ asked who a party
   should ask about whether to mediate. The topic was covered, but no block answered that directly.
   Every past-paper and Sample Question has since been checked against the block it relies on.
5. **Non-core is examined.** The liquidator question came from a section the Learning Plan marks
   non-core. Non-core blocks now have the same depth as core ones.
6. **One scenario per Pre-write.** A Pre-write that branches ("if he pleaded guilty… if he claimed
   trial…") is hard to use in a time-pressured exam. Each scenario now has its own labelled Pre-write.
7. **Contact Session slides can be more current than the lectures.** The 2026 lecture slides gave the
   SGX Mainboard profit test as S$30m. The Banking Contact Session 2 slides and a SILE announcement
   gave the revised S$10m. Read every Contact Session deck and announcement, not just the lectures.
8. **Cite the authority, not the slide.** An answer that cites "CG4 s3" or "L1 s14" can't be used in
   the exam. The packs cite only cases, statutes, rules, PDs and codes. Slides appear only in Source
   notes.

## Updating the packs for your batch

**You need:** Python 3 with `pypdf` (`pip install pypdf`), Google Chrome (set `CHROME` to its binary
if it isn't at the macOS default path) and, for searching PDFs, `pdftotext` (poppler).

1. Put your batch's course library in `Bar Exam/` (git-ignored), in the same layout:
   `Modules/<module>/<n. subject>/`, `Sample Questions/`, `Seniors Notes/`. Each pack's `coverage.md`
   lists the sources it was built from.
2. Edit the Markdown in `study/<pack>/`. File formats are in `ARCHITECTURE.md` and writing rules in
   `RULES.md`.
3. After every change, run `python3 tools/build_pack.py <pack> --check`. It checks every
   coverage row, block and link.
4. Change `EDITION` at the top of `tools/build_pack.py` to name your edition, then run
   `python3 tools/build_final.py` (all packs) or `python3 tools/build_final.py <pack> …`. It rebuilds
   every PDF and replaces the old ones.

With Claude Code, start from `CLAUDE.md` and `AGENTS.md`: one main session coordinates, and one
session per paper does the writing.

## Repo map

| Path | What it holds |
|---|---|
| `study/<pack>/` | Each pack's Markdown sources and its final PDFs |
| `tools/` | `build_pack.py` (packs, Topic packs, Model Q&A, checks), `build_practice.py`, `build_concepts.py`, `build_final.py`, `check_model_qna.py`, `assemble_eth_questions.py` |
| `PRD.md`, `ARCHITECTURE.md`, `SCHEMA.md`, `RULES.md` | How the packs were scoped and built, and the rules for writing them |
| `CLAUDE.md`, `AGENTS.md`, `SKILLS.md` | Instructions for Claude Code sessions |
| `archive/2026-S2/` | Bennett's 2026 audits, progress logs, weak-spot lists and study schedule, kept as history |
| `_bmad/`, `_bmad-output/`, `.claude/skills/` | BMAD planning tooling and the drafts of the planning documents |
