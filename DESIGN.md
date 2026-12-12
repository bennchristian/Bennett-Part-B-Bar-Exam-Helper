# DESIGN — Part B Bar Exam Helper

The only things a reader looks at are the PDFs, so the visual system is the print stylesheet
in `tools/build_pack.py` (`CSS`), shared by every builder (`build_practice.py` and
`build_concepts.py` add a few rules of their own). Change it there, not per pack. It is
built for Ctrl-F on a second screen in an open-book exam: plain, dense, and searchable.

| Element | Rule |
|---|---|
| Page | A4, margins 16/14/15 mm; running header = paper name · `final` (top left), `p N of M` (top right) |
| Cover | `h1` title, then the edition line (bold, dark red `#7a1f1f`) from `EDITION` in `build_pack.py` |
| Body | Georgia 10.5 pt, line height 1.45; headings `h2` 13 pt with a rule, `h3` 11.5 pt |
| Keywords and source notes | Small grey (8–8.5 pt), so search hits them but the eye skips them |
| Rule in full box | Grey box (`.box`) with one line per limb; reference only, never retyped |
| Tables | 8.5 pt with light borders; Subject and Topic rows shaded |
| Links | Dark blue `#003b8e`, no underline; every Cheatsheet answer line prints its target's page |
| Non-core | Blue `#1546c8` (`.nc`) — the only colour that carries meaning; unlabelled means core |

No diagrams (the build fails on a Mermaid fence): diagrams don't survive Ctrl-F.

In 2026 Bennett's tracker artifact used one colour per module (DRP blue, ETH red, PCP green,
CCP amber, CLK purple; written papers solid, MCQ hatched). It is history
(`archive/2026-S2/study-plan.md`); the PDFs don't use those colours.
