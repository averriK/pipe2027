"""Joins a step 2 lot into the blocks of the book.

A candidate is named as its block, _chapters/<chapter>.<section>.<university>.md. One
with no block yet becomes the block. A course bullet replaces the bullet of the same
code in the block. A syllabus or bibliography candidate replaces what the block holds
for the same codes. Each bibliography entry of the lot is appended to the file of the
university of its key. Candidates of any other section are left for a decision by hand.
Stops before writing if a key or a URL of the lot is already in that file.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]

SECTIONS = ["courses", "syllabus", "bibliography"]
ENTRY = r"^@\w+\{(([A-Za-z]+)\w+),.*?^\s*url\s*=\s*\{(.*?)\}.*?^\}"


def code(s):
    return " ".join(s.lstrip("-* ").split()[:2]).rstrip(",").lower()


def joinBlock(text, Candidate, name):
    """Returns the text of the block `name` with the lines of its candidate joined in."""
    Lines = text.strip("\n").split("\n")
    if ".courses." in name:
        for s in Candidate:
            if not s.startswith("- "):
                continue
            IDX = [k for k, x in enumerate(Lines) if x.startswith("- ") and code(x) == code(s)]
            if len(IDX) != 1:
                raise SystemExit(f"{name}: {len(IDX)} bullets for {code(s)}")
            Lines[IDX[0]] = s
        return "\n".join(Lines) + "\n"
    Codes = {code(s) for s in Candidate if s.startswith("**")}
    Kept, replaced = [], False
    for s in Lines:
        if s.startswith("**"):
            replaced = code(s) in Codes
        if not replaced and not (s.startswith("- ") and code(s) in Codes):
            Kept.append(s)
    return "\n\n".join(x for x in ["\n".join(Kept).strip("\n"), "\n".join(Candidate)] if x) + "\n"


def main():
    OUT, n = {}, 0
    for Entry in re.finditer(ENTRY, (LOT / "references.add.bib").read_text(encoding="utf-8"), flags=re.M | re.S):
        key, university, url = Entry.groups()
        Bib = ROOT / "bib" / f"{university}.bib"
        text = OUT.get(Bib) or Bib.read_text(encoding="utf-8")
        Present = [x for x in (key, url) if "{" + x + "," in text or "{" + x + "}" in text]
        if Present:
            raise SystemExit(f"already in bib/{Bib.name}: {Present}")
        OUT[Bib] = text.rstrip("\n") + "\n\n" + Entry.group() + "\n"
        n += 1

    Candidates = {}
    for FILE in sorted((LOT / "_chapters").glob("*.md")):
        if FILE.name.split(".")[1] not in SECTIONS:
            print("not joined:", FILE.name)
            continue
        Candidate = FILE.read_text(encoding="utf-8").strip("\n").split("\n")
        Candidates[FILE.name] = Candidate
        Block = ROOT / "_chapters" / FILE.name
        if Block.exists():
            OUT[Block] = joinBlock(Block.read_text(encoding="utf-8"), Candidate, FILE.name)
        else:
            OUT[Block] = "\n".join(Candidate) + "\n"
            print("new block:", FILE.name)

    for path, text in OUT.items():
        path.write_text(text, encoding="utf-8")
    for name, Candidate in Candidates.items():
        Lines = (ROOT / "_chapters" / name).read_text(encoding="utf-8").split("\n")
        Lost = [s for s in Candidate if s and s not in Lines]
        print(name, "lines", sum(bool(s) for s in Candidate), "lost", len(Lost))
    print("bib entries added", n)


main()
