"""Joins a step 2 lot into the book fragments.

A course bullet replaces the bullet of the same code in the tab of its university. A
syllabus or bibliography block replaces what that tab holds for the same codes, or opens
the fragment when the chapter has none. The lot's bibliography entries are appended.
Fragments of any other section are left for a decision by hand. Stops before writing if
a key or a URL of the lot is already in the book's bibliography.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]

OPEN = '::: {.panel-tabset group="university"}'


def code(s):
    return " ".join(s.lstrip("-* ").split()[:2]).rstrip(",").lower()


def joinTab(text, label, Block, name):
    """Returns the fragment text with the lot's block joined into the tab `label`."""
    Lines = text.split("\n")
    if label not in Lines:
        if name.endswith(".courses.md"):
            raise SystemExit(f"{name}: tab {label} not found")
        i = next(k for k, s in enumerate(Lines) if s == ":::" or (s.startswith("### ") and s.lower() > label.lower()))
        Lines[i:i] = [label, ""]
    i = Lines.index(label)
    j = next(k for k in range(i + 1, len(Lines)) if Lines[k].startswith(("### ", ":::")))
    if name.endswith(".courses.md"):
        for s in Block:
            if not s.startswith("- "):
                continue
            IDX = [k for k in range(i, j) if Lines[k].startswith("- ") and code(Lines[k]) == code(s)]
            if len(IDX) != 1:
                raise SystemExit(f"{name}: {len(IDX)} bullets for {code(s)}")
            Lines[IDX[0]] = s
        return "\n".join(Lines)
    Codes = {code(s) for s in Block if s.startswith("**")}
    Kept, replaced = [], False
    for s in Lines[i + 1:j]:
        if s.startswith("**"):
            replaced = code(s) in Codes
        if not replaced and not (s.startswith("- ") and code(s) in Codes):
            Kept.append(s)
    Parts = [label, "\n".join(Kept).strip("\n"), "\n".join(Block)]
    Lines[i:j] = "\n\n".join(x for x in Parts if x).split("\n") + [""]
    return "\n".join(Lines)


def main():
    Bib = ROOT / "bib/references.bib"
    Add = (LOT / "references.add.bib").read_text(encoding="utf-8").strip("\n")
    Entries = re.findall(r"^@\w+\{(\w+),.*?^\s*url\s*=\s*\{(.*?)\}", Add, flags=re.M | re.S)
    text = Bib.read_text(encoding="utf-8")
    Present = [x for pair in Entries for x in pair if "{" + x + "," in text or "{" + x + "}" in text]
    if Present:
        raise SystemExit(f"already in bib/references.bib: {Present}")

    OUT = {Bib: text.rstrip("\n") + "\n\n" + Add + "\n"}
    Blocks = {}
    for FILE in sorted((LOT / "_chapters").glob("*.md")):
        if not FILE.name.endswith((".courses.md", ".syllabus.md", ".bibliography.md")):
            print("not joined:", FILE.name)
            continue
        label, *Block = FILE.read_text(encoding="utf-8").strip("\n").split("\n")
        Block = "\n".join(Block).strip("\n").split("\n")
        Blocks[FILE.name] = Block
        Fragment = ROOT / "_chapters" / FILE.name
        if Fragment.exists():
            OUT[Fragment] = joinTab(Fragment.read_text(encoding="utf-8"), label, Block, FILE.name)
        else:
            OUT[Fragment] = "\n\n".join([OPEN, label, "\n".join(Block), ":::"]) + "\n"
            print("new fragment:", FILE.name)

    for path, text in OUT.items():
        path.write_text(text, encoding="utf-8")
    for name, Block in Blocks.items():
        Lines = (ROOT / "_chapters" / name).read_text(encoding="utf-8").split("\n")
        Lost = [s for s in Block if s and s not in Lines]
        print(name, "lines", sum(bool(s) for s in Block), "lost", len(Lost))
    print("bib entries added", len(Entries))


main()
