"""Splits two subjects of the base into the two disciplines each one joined.

python3 -I -B dev/SoT/deep-research/split_subjects.py <root>

"Histology and Pathology" (histopath) becomes Histology and Pathology; "Signals and Imaging" (signals)
becomes Signals and Imaging. It changes the chapter of each course in courses.tsv, the prefix of its
fragment in _chapters/, the subject of each book in books.tsv and the two chapters in params.yml. It runs
once: it stops if params.yml no longer has the chapter histopath.
"""
import re
import sys
from pathlib import Path

# The courses of each split chapter that go to the first discipline, by university and course of
# courses.tsv; the others go to the second.
FIRST = {
    "histopath": ("histology", "pathology", ("Edinburgh.BIME11111", "UF.GMS5630", "Queens.ANAT309", "UCLA.PATHX406", "UTArlington.BIOL5341")),
    "signals": ("signals", "imaging", ("CWRU.EBME421", "Columbia.BMENE4420", "JHU.EN585732", "Purdue.BME51100", "SouthernCalifornia.BME513", "UTHealth.BMI6331")),
}
# A course of both disciplines is listed in both subjects.
BOTH = ("UTHealth.BMI6331",)
TITLES = {"histology": "Histology", "pathology": "Pathology", "signals": "Signals", "imaging": "Imaging"}
# The subject of each work of histopath, that of the course whose page lists it; every work of signals is
# listed by a course of imaging.
WORKS = {"w058": "histology", "w072": "histology", "w073": "histology", "w070": "pathology", "w071": "pathology", "w074": "pathology"}
COUNTS = {"histology": 5, "pathology": 9, "signals": 6, "imaging": 20}
LEVELS = {"UG": "Undergraduate", "G": "Graduate", "UG, G": "Undergraduate, Graduate"}


def main():
    ROOT = Path(sys.argv[1])
    Params = ROOT / "params.yml"
    text = Params.read_text(encoding="utf-8")
    if "    - key: histopath\n" not in text:
        sys.exit("split: params.yml has no chapter histopath")
    for old, (first, second, _) in FIRST.items():
        # The lines of a chapter after its title: its part and its books.
        Entry = re.search(rf"    - key: {old}\n      title: .+\n((?:      .*\n)+)", text)
        assert Entry, old
        text = text.replace(Entry.group(), "".join(f"    - key: {k}\n      title: {TITLES[k]}\n{Entry.group(1)}" for k in (first, second)))

    Registry = ROOT / "courses.tsv"
    Rows = [s.split("\t") for s in Registry.read_text(encoding="utf-8").splitlines()]
    OUT = []
    Moves = []
    for ROW in Rows:
        if ROW[0] not in FIRST:
            OUT.append(ROW)
            continue
        first, second, Courses = FIRST[ROW[0]]
        course = ROW[1] + "." + ROW[2]
        for k in ([first] if course in Courses else []) + ([second] if course not in Courses or course in BOTH else []):
            OUT.append([k] + ROW[1:])
            Moves.append((f"{ROW[0]}.{course}.md", f"{k}.{course}.md"))
    Found = {k: sum(1 for x in OUT if x[0] == k) for k in COUNTS}
    assert Found == COUNTS, Found
    # The level of a course is written in full: the registry held it as initials.
    assert OUT[0][4] == "level" and {x[4] for x in OUT[1:]} <= {""} | set(LEVELS), {x[4] for x in OUT[1:]}
    for ROW in OUT[1:]:
        ROW[4] = LEVELS.get(ROW[4], "")

    Books = ROOT / "books.tsv"
    Lines = [s.split("\t") for s in Books.read_text(encoding="utf-8").splitlines()]
    assert Lines[0][:2] == ["subject", "work"], Lines[0]
    for ROW in Lines[1:]:
        if ROW[0] == "histopath":
            ROW[0] = WORKS[ROW[1]]
        elif ROW[0] == "signals":
            ROW[0] = "imaging"

    Folder = ROOT / "_chapters"
    Sources = {old for old, _ in Moves if (Folder / old).exists()}
    assert not [new for _, new in Moves if (Folder / new).exists() and new not in Sources], "a fragment of a new subject exists"
    Texts = {old: (Folder / old).read_text(encoding="utf-8") for old in Sources}
    for old in Sources:
        (Folder / old).unlink()
    for old, new in Moves:
        if old in Texts:
            (Folder / new).write_text(Texts[old], encoding="utf-8")
    Params.write_text(text, encoding="utf-8")
    Registry.write_text("".join("\t".join(x) + "\n" for x in OUT), encoding="utf-8")
    Books.write_text("".join("\t".join(x) + "\n" for x in Lines), encoding="utf-8")
    (ROOT / "_book" / "histopath.qmd").unlink()
    print(Found, "|", len(Sources), "fragments moved to", sum(1 for old, _ in Moves if old in Texts), "| books:", {k: sum(1 for x in Lines if x[0] == k) for k in COUNTS})


if __name__ == "__main__":
    main()
