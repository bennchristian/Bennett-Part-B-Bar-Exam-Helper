"""Rebuild every PDF of every pack under its final name, and delete the versioned PDFs it replaces.

Usage: python3 tools/build_final.py [<pack folder> ...]      (no argument = all nine packs)

For each pack, in order (stops at the first failure, old PDFs kept):
  1. build_pack.py <pack> --check                         (must pass)
  2. build_pack.py <pack>               → <prefix>-reference-pack-final.pdf
  3. build_pack.py <pack> --topic N     → <prefix>-<N>-<slug>-reference-pack-final.pdf (multi-Subject Papers)
  4. build_pack.py <pack> --questions   → <prefix>-model-questions-final.pdf
  5. build_practice.py <paper>          → <paper>-practice-final.pdf (once per Paper; drp-w in drp-w-cl/)
  6. build_concepts.py <pack>           → <pack>-key-concepts-final.pdf (if the Markdown exists)
  7. drp-m only: arbitration-explained.html → arbitration-explained-final.pdf
Then deletes the superseded generated PDFs in that folder (…-v<n>.pdf, unversioned practice and
key-concepts PDFs). It never touches authorities/ or any other file.

The label printed on every cover comes from build_pack.EDITION; change it there, not here.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
sys.path.insert(0, str(TOOLS))
import build_pack as bp  # noqa: E402

# pack folder → (Paper, file prefix, Topic-pack slugs by Subject; None = single-Subject pack)
PACKS = {
    "eth-w":    ("eth-w", "eth",   None),
    "drp-w-cl": ("drp-w", "drpcl", None),
    "drp-w-wa": ("drp-w", "drpwa", None),
    "drp-m":    ("drp-m", "drpm",  ["arbitration", "mediation"]),
    "pcp-w":    ("pcp-w", "pcpw",  ["criminal", "family"]),
    "pcp-m":    ("pcp-m", "pcpm",  ["probate", "conveyancing", "muslim", "employment", "pipd"]),
    "ccp-1":    ("ccp-1", "ccp1",  ["banking", "governance", "insolvency", "admiralty"]),
    "ccp-2":    ("ccp-2", "ccp2",  ["ip", "ma", "competition", "tax"]),
    "clk-m":    ("clk-m", "clk",   ["data-cyber", "lawtech", "comparative", "conflicts"]),
}
QUESTIONS = {"drp-w-cl": "cl-model-questions.md", "drp-w-wa": "wa-model-questions.md"}  # else model-questions.md
PRACTICE_FOLDER = {"drp-w": "drp-w-cl"}  # Paper → folder its practice PDF is written to


def run(*args):
    print("  $", " ".join(args), flush=True)
    r = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)
    tail = (r.stdout + r.stderr).strip().splitlines()[-3:]
    for line in tail:
        print("    " + line)
    if r.returncode:
        raise SystemExit(f"FAILED ({r.returncode}): {' '.join(args)}")


def move(src, dst):
    os.replace(src, dst)
    print(f"  → {dst.relative_to(ROOT)}")


def build(folder, done_practice):
    paper, prefix, slugs = PACKS[folder]
    d = ROOT / "study" / folder
    made = set()
    print(f"== {folder}", flush=True)
    run("tools/build_pack.py", folder, "--check")

    run("tools/build_pack.py", folder)
    made.add(f"{prefix}-reference-pack-final.pdf")
    move(d / "reference-pack.pdf", d / f"{prefix}-reference-pack-final.pdf")

    for n, slug in enumerate(slugs or []):
        run("tools/build_pack.py", folder, "--topic", str(n))
        name = f"{prefix}-{n}-{slug}-reference-pack-final.pdf"
        made.add(name)
        move(d / f"reference-pack-{n}.pdf", d / name)

    qsrc = d / QUESTIONS.get(folder, "model-questions.md")
    copy = d / "model-questions.md" if qsrc.name != "model-questions.md" else None
    if copy:
        shutil.copyfile(qsrc, copy)
    try:
        run("tools/build_pack.py", folder, "--questions")
    finally:
        if copy:
            copy.unlink()
    made.add(f"{prefix}-model-questions-final.pdf")
    move(d / "model-questions.pdf", d / f"{prefix}-model-questions-final.pdf")

    if paper not in done_practice:
        run("tools/build_practice.py", paper)
        pd = ROOT / "study" / PRACTICE_FOLDER.get(paper, paper)
        move(pd / f"{paper}-practice.pdf", pd / f"{paper}-practice-final.pdf")
        done_practice.add(paper)
        if pd == d:
            made.add(f"{paper}-practice-final.pdf")

    if (d / f"{folder}-key-concepts.md").exists():
        run("tools/build_concepts.py", folder)
        made.add(f"{folder}-key-concepts-final.pdf")
        move(d / f"{folder}-key-concepts.pdf", d / f"{folder}-key-concepts-final.pdf")

    if folder == "drp-m" and (d / "arbitration-explained.html").exists():
        with tempfile.TemporaryDirectory() as t:
            pdf = Path(t) / "out.pdf"
            bp.print_pdf((d / "arbitration-explained.html").read_text(), pdf, Path(t))
            shutil.copyfile(pdf, d / "arbitration-explained-final.pdf")
        made.add("arbitration-explained-final.pdf")
        print(f"  → study/{folder}/arbitration-explained-final.pdf")

    # Delete the generated PDFs these replace: versioned packs and Model Q&A, and the unversioned
    # practice, key-concepts and explainer PDFs. Nothing else in the folder is touched.
    stale = [p for p in d.glob("*.pdf") if p.name not in made and (
        (p.name.startswith(prefix + "-") and "-v" in p.name and p.name.rsplit("-v", 1)[1][:-4].isdigit())
        or p.name in (f"{paper}-practice.pdf", f"{folder}-key-concepts.pdf", "arbitration-explained.pdf"))]
    for p in stale:
        p.unlink()
        print(f"  deleted {p.relative_to(ROOT)}")


def main():
    folders = sys.argv[1:] or list(PACKS)
    bad = [f for f in folders if f not in PACKS]
    if bad:
        print(f"unknown pack folder(s): {', '.join(bad)}; one of {', '.join(PACKS)}", file=sys.stderr)
        return 2
    done_practice = set()  # build_practice reads the Markdown of both drp-w packs, so once is enough
    for f in folders:
        build(f, done_practice)
    print("All final PDFs built.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
