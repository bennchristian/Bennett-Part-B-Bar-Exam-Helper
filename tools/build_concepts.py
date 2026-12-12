"""Build a pack's key-concepts PDF ("the harder concepts, explained simply") from its Markdown.

Usage: python3 tools/build_concepts.py <pack folder>      e.g. pcp-m, ccp-1, drp-w-cl

Reads study/<pack>/<pack>-key-concepts.md and writes study/<pack>/<pack>-key-concepts.pdf
(tools/build_final.py then renames it to ...-final.pdf). The Markdown is rendered by
build_pack.md(), so '> ' lines are boxes ("Side chat" boxes, worked examples) and tables,
lists and links work as in the packs. Each '## ' Topic starts a new page.
Exit 0: built. Exit 1: failed, the old PDF is kept. Exit 2: bad argument or no file.
"""
import html
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pack as bp  # noqa: E402  (md, CSS, print_pdf, EDITION, HEADER)

KCSS = """
h2{break-before:page}
.box ul,.box ol{list-style:revert;padding-left:18px}
.box{break-inside:avoid}
"""


def main():
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    folder = sys.argv[1]
    d = bp.ROOT / "study" / folder
    src, dst = d / f"{folder}-key-concepts.md", d / f"{folder}-key-concepts.pdf"
    if not src.exists():
        print(f"{src.relative_to(bp.ROOT)} does not exist", file=sys.stderr)
        return 2
    text = src.read_text()
    title = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), f"{folder} key concepts")
    body = bp.md(text, src.name)
    # md() prints '# ' as h2; make the file's title the h1, with the edition line under it.
    body = re.sub(r"<h2 class='[^']*'>(.*?)</h2>", lambda m: f"<h1>{m.group(1)}</h1>"
                  f"<p class='edition'>{html.escape(bp.EDITION)}</p>", body, count=1)
    css = bp.CSS.replace("PAPER_NAME", f"{folder.upper()} key concepts · {bp.HEADER}") + KCSS
    doc = (f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
           f"<style>{css}</style></head><body>{body}</body></html>")
    if bp.ERRORS:
        print("BUILD FAILED:\n  " + "\n  ".join(bp.ERRORS), file=sys.stderr)
        return 1
    with tempfile.TemporaryDirectory() as t:
        pdf = Path(t) / "out.pdf"
        try:
            bp.print_pdf(doc, pdf, Path(t))
        except RuntimeError as e:
            print(f"BUILD FAILED: {e}; {dst.relative_to(bp.ROOT)} left unchanged", file=sys.stderr)
            return 1
        part = d / f".{dst.name}.part"
        part.write_bytes(pdf.read_bytes())
        os.replace(part, dst)
    pages = len(bp.PdfReader(dst).pages)
    print(f"Built {dst.relative_to(bp.ROOT)}: {pages} pages, {datetime.now():%d %b %Y %H:%M}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
