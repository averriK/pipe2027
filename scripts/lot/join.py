"""Joins a step 2 lot into the blocks of the book.

A candidate is named as its block, _chapters/<chapter>.<section>.<university>.md. One
with no block yet becomes the block. In a Courses block a course bullet replaces the
bullet of the same course in the same group of its route (verified, or under Candidates),
or is added to that group; a new route goes first in the block. A course the lot verified
leaves the Candidates of its route when a code names it; one named only by its title
stops the join, for a decision by hand. A syllabus or bibliography candidate
replaces what the block holds for the same courses. Each bibliography entry of the lot
is appended to the file of the university of its key. Candidates of any other section
are left for a decision by hand. Stops before writing if a key or a URL of the lot is
already in that file.
"""
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
LOT = ROOT / sys.argv[2]

SECTIONS = ["courses", "syllabus", "bibliography"]
ENTRY = r"^@\w+\{(([A-Za-z]+)\w+),.*?^\s*url\s*=\s*\{(.*?)\}.*?^\}"
CANDIDATES = "**Candidates**"


def course(s):
    """Returns the course a bullet or a course line names: its code, which ends at the last of its first four words that holds a digit, or its whole title when it has no code."""
    Words = re.split(r", | \[@", s.strip("-* "))[0].split()
    IDX = [k for k, x in enumerate(Words[:4]) if re.search(r"\d", x)]
    return " ".join(Words[:IDX[-1] + 1] if IDX else Words).lower()


def addBullet(Lines, route, listed, s):
    """Returns the lines of a Courses block with the bullet `s` at the end of its group, verified or under Candidates, which is opened when the block lacks it; a new route goes first."""
    if route not in Lines:
        return [route, ""] + ([CANDIDATES, ""] if listed else []) + [s, ""] + Lines
    i = Lines.index(route)
    j = next((k for k in range(i + 1, len(Lines)) if Lines[k].startswith("**") and Lines[k] != CANDIDATES), len(Lines))
    c = next((k for k in range(i + 1, j) if Lines[k] == CANDIDATES), j)
    if listed and c == j:
        return Lines[:j] + ["", CANDIDATES, "", s, ""] + Lines[j:]
    a, b = (c, j) if listed else (i, c)
    Bullets = [k for k in range(a + 1, b) if Lines[k].startswith("- ")]
    if Bullets:
        return Lines[:Bullets[-1] + 1] + [s] + Lines[Bullets[-1] + 1:]
    return Lines[:a + 1] + ["", s, ""] + Lines[a + 1:]


def tidy(Lines):
    """Returns the lines without a Candidates group that has no bullet left, without doubled blank lines and without blank lines at the end."""
    OUT = []
    for k, x in enumerate(Lines):
        if x == CANDIDATES:
            j = next((i for i in range(k + 1, len(Lines)) if Lines[i].startswith("**")), len(Lines))
            if not any(v.startswith("- ") for v in Lines[k + 1:j]):
                continue
        if x or (OUT and OUT[-1]):
            OUT.append(x)
    while OUT and not OUT[-1]:
        OUT.pop()
    return OUT


def joinCourses(text, Candidate, name):
    """Returns the text of the Courses block `name` with the bullets of its candidate, each in its group: under its route, verified or under Candidates."""
    Lines = text.strip("\n").split("\n")
    route, listed = "", False
    for s in Candidate:
        if s == CANDIDATES:
            listed = True
        elif s.startswith("**"):
            route, listed = s, False
        if not s.startswith("- "):
            continue
        # The bullets of the block that name the same course under the same route, and whether each is under Candidates.
        Same, where, under = [], "", False
        for k, x in enumerate(Lines):
            if x == CANDIDATES:
                under = True
            elif x.startswith("**"):
                where, under = x, False
            elif x.startswith("- ") and where == route and course(x) == course(s):
                Same.append((k, under))
        if len(Same) > 1:
            raise SystemExit(f"{name}: {len(Same)} bullets for {course(s)} under {route}")
        if Same and Same[0][1] == listed:
            Lines[Same[0][0]] = s
            continue
        if Same:
            # The lot verified a course the block has under Candidates. Only a code names it safely: a title can be the first of several in one bullet.
            if listed or not re.search(r"\d", course(s)):
                raise SystemExit(f"{name}: {course(s)} is in the other group of {route}: join it by hand")
            del Lines[Same[0][0]]
        Lines = addBullet(Lines, route, listed, s)
    return "\n".join(tidy(Lines)) + "\n"


def joinBlocks(text, Candidate):
    """Returns the text of a Syllabus or Bibliography block with the course blocks of its candidate in place of what it holds for the same courses."""
    Courses = {course(s) for s in Candidate if s.startswith("**")}
    Kept, replaced = [], False
    for s in text.strip("\n").split("\n"):
        if s.startswith("**"):
            replaced = course(s) in Courses
        # A bullet that opens with a course is what the dump left for it; a list item opens with its quote.
        if not replaced and not (s.startswith("- ") and not s.startswith('- "') and course(s) in Courses):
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
        section = FILE.name.split(".")[1]
        if section not in SECTIONS:
            print("not joined:", FILE.name)
            continue
        Candidate = FILE.read_text(encoding="utf-8").strip("\n").split("\n")
        Candidates[FILE.name] = Candidate
        Block = ROOT / "_chapters" / FILE.name
        if not Block.exists():
            OUT[Block] = "\n".join(Candidate) + "\n"
            print("new block:", FILE.name)
        elif section == "courses":
            OUT[Block] = joinCourses(Block.read_text(encoding="utf-8"), Candidate, FILE.name)
        else:
            OUT[Block] = joinBlocks(Block.read_text(encoding="utf-8"), Candidate)

    for path, text in OUT.items():
        path.write_text(text, encoding="utf-8")
    for name, Candidate in Candidates.items():
        Lines = (ROOT / "_chapters" / name).read_text(encoding="utf-8").split("\n")
        Lost = [s for s in Candidate if s and s not in Lines]
        print(name, "lines", sum(bool(s) for s in Candidate), "lost", len(Lost))
    print("bib entries added", n)


main()
