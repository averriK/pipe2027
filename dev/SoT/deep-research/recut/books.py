"""Moves the books of the courses of one subject to the bibliography of the subject.

python3 -I -B dev/SoT/deep-research/recut/books.py <root> <chapter>

It reads the fragments of the courses of <chapter> in the order of courses.tsv. A list whose label names books
leaves its fragment, and its items go to _chapters/<chapter>.bibliography.md: one line for each book, with the
citations of the pages that list it. Two items are one book when they print the same ISBN or the same text;
the book keeps the text of the first. A fragment left without text is removed.

It runs once for a chapter: it stops if the bibliography of the chapter exists.
"""
import csv
import re
import sys
from pathlib import Path

CITE = r"\[[^\]]*(?<!\\)@[^\]]*\]"
KEY = r"(?<!\\)@([\w:.-]+)"
# The label of a list of books.
LABEL = r"\*\*(\w+ )?[Bb]ooks\*\*"
# The ten or thirteen characters of an ISBN, with or without hyphens.
ISBN = r"ISBN(?:-1[03])?:?\s*((?:[\dX]-?){10,13})"
# A bookstore notice is not a book.
NOTICE = r"^ecampus - |no course materials required"


def main():
    ROOT = Path(sys.argv[1])
    CHAPTER = sys.argv[2]
    Target = ROOT / "_chapters" / f"{CHAPTER}.bibliography.md"
    if Target.exists():
        sys.exit(f"books: {Target.name} exists")
    with open(ROOT / "courses.tsv", encoding="utf-8", newline="") as stream:
        Courses = [ROW for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE) if ROW["chapter"] == CHAPTER]
    Books = {}
    Fragments = {}
    for ROW in Courses:
        FILE = ROOT / "_chapters" / ".".join([CHAPTER, ROW["university"], ROW["course"], "md"])
        if not FILE.exists():
            continue
        Lines = FILE.read_text(encoding="utf-8").splitlines()
        Kept = []
        # The keys the label of the open list of books cites; None outside one.
        Label = None
        for s in Lines:
            if re.match(LABEL, s):
                Label = re.findall(KEY, s)
            elif Label is not None and not s.strip():
                continue
            elif Label is not None and s.startswith("- "):
                text = re.sub(r"\s*" + CITE, "", s[2:])
                if re.search(NOTICE, text, flags=re.I):
                    print("notice:", FILE.name, text)
                    continue
                Isbn = re.search(ISBN, text, flags=re.I)
                ENTRY = Books.setdefault(Isbn.group(1).replace("-", "").upper() if Isbn else re.sub(r"\W", "", text).lower(), (text, []))
                ENTRY[1].extend(k for k in re.findall(KEY, s) or Label if k not in ENTRY[1])
            else:
                Label = None
                Kept.append(s)
        if len(Kept) < len(Lines):
            while Kept and not Kept[-1].strip():
                Kept.pop()
            Fragments[FILE] = Kept
    for FILE, Kept in Fragments.items():
        if Kept:
            FILE.write_text("\n".join(Kept) + "\n", encoding="utf-8")
        else:
            FILE.unlink()
    if Books:
        Target.write_text("".join(f"- {text} [{'; '.join('@' + k for k in Keys)}]\n" for text, Keys in Books.values()), encoding="utf-8")
    print(CHAPTER, len(Books), "books,", len(Fragments), "fragments without their lists")


if __name__ == "__main__":
    main()
