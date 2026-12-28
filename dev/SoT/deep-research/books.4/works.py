"""Adds to books.tsv the books of the guides of UAB that enter the registry.

python3 -I -B dev/SoT/deep-research/books.4/works.py <root>

A book of a guide enters as a new work when two guides of its subject list it, and as one more page of a work
when the registry already has it in that subject. Each text is the lines of read.tsv, the reading of the guides
beside this script, whose numbers are given here. Nothing is requested.

It runs once: it stops if books.tsv already lists a page of UAB.
"""
import csv
import re
import sys
from pathlib import Path

FOLDER = Path(__file__).parent
# The reference of each new work: author, title, edition, publisher, year and ISBN, each as one of its guides prints it.
WORKS = {
    "w132": (r"Quesada, Emilia \[i altres\]", "Microbiología esencial", "", "Editorial Médica Panamericana", "2019", ""),
    "w133": ("Doran, Pauline M.", "Bioprocess engineering principles", "3rd ed.", "Academic Press", "2025", ""),
    "w134": ("Doran, Pauline M.", "Principios de ingeniería de los bioprocesos", "", "Acribia", "1998", ""),
    "w135": ("Gòdia, F., López, J.", "Ingeniería Bioquímica", "", "Editorial Síntesis", "1998", ""),
    "w136": ("Blanch, H.W., Clark, D.S.", "Biochemical Engineering", "", "Marcel Dekker", "1996", ""),
    "w137": ("Andreas Hofmann and Samuel Clokie", "Wilson and Walker's Principles and Techniques of Biochemistry and Molecular Biology", "8th Edition", "Cambridge University Press", "2018", "9781316614761"),
}
# Each row: subject, work, page and the lines of the page that print the book. The first row of a new work is its newest edition.
ROWS = (
    ("biology", "n013", "UAB2026w", (1178,)),
    ("biology", "n014", "UAB2026w", (1173, 1174, 1175)),
    ("biology", "w132", "UAB2026n", (969,)),
    ("biology", "w132", "UAB2026ac", (822,)),
    ("biotech", "w133", "UAB2026k", (763,)),
    ("biotech", "w133", "UAB2026i", (678,)),
    ("biotech", "w134", "UAB2026k", (785,)),
    ("biotech", "w134", "UAB2026i", (677,)),
    ("biotech", "w135", "UAB2026i", (679,)),
    ("biotech", "w135", "UAB2026z", (791,)),
    ("biotech", "w136", "UAB2026i", (681,)),
    ("biotech", "w136", "UAB2026z", (792,)),
    ("biochem", "w137", "UAB2026g", (733,)),
    ("biochem", "w137", "UAB2026ab", (657, 658, 659)),
)


def readBook(Lines):
    """Returns the reference the lines `Lines` of a guide print, without its list marker and without the first letters of its author, which a guide repeats after some references."""
    s = re.sub(r"^[-•]\s*", "", " ".join(Lines))
    return re.sub(r"^((\w{2,4}).*)\s\2$", r"\1", s)


def main():
    Registry = Path(sys.argv[1]) / "books.tsv"
    Rows = Registry.read_text(encoding="utf-8")
    if "\tUAB2026" in Rows:
        sys.exit("works: books.tsv already lists a page of UAB")
    References = {s.split("\t")[1]: tuple(s.split("\t")[2:8]) for s in Rows.splitlines()[1:]}
    References.update(WORKS)
    with open(FOLDER / "read.tsv", encoding="utf-8", newline="") as stream:
        Read = {(ROW["page"], int(ROW["line"])): ROW["text"] for ROW in csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)}
    for subject, work, page, Numbers in ROWS:
        Rows += "\t".join([subject, work, *References[work], page, readBook([Read[page, n] for n in Numbers])]) + "\n"
    Registry.write_text(Rows, encoding="utf-8")
    print(len(ROWS), "rows,", len(WORKS), "new works")


if __name__ == "__main__":
    main()
