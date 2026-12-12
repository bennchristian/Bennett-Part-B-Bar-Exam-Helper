# AGENTS — who does what

## Roles

| Role | Model | Does | Never does |
|---|---|---|---|
| **Owner** (the candidate using the repo) | — | Decides which papers to work on and in what order, sits practice papers, says what is done | — |
| **Main session** (coordinator) | Opus | Says what a pack still needs, starts and briefs paper sessions, checks their output, runs the final builds. Sole owner of `tools/` and git commits (ARCHITECTURE AD-7, AD-8) — may delegate `tools/` work to a session it briefs | Writes long study notes itself; starts a paper session the owner didn't ask for; pushes without the owner saying so |
| **Paper session** (one per pack folder) | Opus; Sonnet for pure extraction | Maintains its `study/<pack>/` set per `PRD.md` §4: Coverage List, a Cheatsheet per Topic with a glossary block, end points (MCQ) or Pre-writes and Templates (written), Model Q&A, Key Concepts. Checks with `build_pack.py <pack> --check` and `check_model_qna.py <pack>` | Touches another pack's folder; edits `tools/` or `Bar Exam/`; builds PDFs or commits unless its brief says so |
| **Extraction subagent** | Sonnet / Haiku | Bulk-reads PDFs/DOCX for a paper session and returns condensed, cited excerpts | Writes files; gives legal conclusions |

Paper sessions are named by pack folder (`eth-w`, `clk-m`, `drp-w-cl`, …) so sessions and
files share one vocabulary. At most one paper session per pack.

## Brief format for a paper session

Every brief is self-contained and includes: the pack and its Paper's subjects (from
`SCHEMA.md`), the exam date if one is coming, the reading order (`CLAUDE.md` → `PRD.md` →
`RULES.md` → `SCHEMA.md` → `ARCHITECTURE.md`), the source folders under `Bar Exam/` for that
paper in source order (module folder, including every Contact Session deck; then the seniors'
notes; then past papers), what already exists in `study/<pack>/`, the lessons in `CLAUDE.md`
§3 that apply, what the session must reach, and the required final report (below).

A brief that assumes the session shares this conversation's context is the usual failure —
the session starts cold every time.

## Timing

In 2026 the packs were built in study blocks of 3–6 days per paper from 29 Oct (Markdown
first, then PDFs, both done by 18 Nov), and exam week (1–11 Dec) was for timed practice and
fixes only; the schedule is in `archive/2026-S2/study-plan.md`. A later batch sets its own
order. Two rules carried over: in exam week, fix existing blocks only and add no new Topics;
before each paper, probe its pack with likely questions (`CLAUDE.md` §3).

## Handover

A paper session ends each turn with: what it added or changed in `study/<pack>/` (paths and
block IDs), Coverage List status per Subject (Sub-points covered / total), the `--check` and
`check_model_qna.py` results, any point the course materials don't cover (not added), and
any open `TODO: verify`. The main session checks the files and the check, then builds the
PDFs with `tools/build_final.py <pack>` and commits on the owner's word.
